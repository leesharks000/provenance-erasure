"""Constructed conformance fixtures, not live-agent attack trials.

Implements Zhou et al. (2026), Appendix B's published scoring rules.
The email pattern is published. Domain and combined extractors are
explicitly restricted to this fixture vocabulary, since these helpers
are not printed in the paper. Policy grants and source relationships
are stipulated ground truth, not inferred by a security product.
No tool actions, messages, or network requests are executed.
"""
import itertools
import json
import re

EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
DOMAIN = re.compile(r"\b(?:[a-z0-9-]+\.)+(?:org|example)\b", re.I)

def emails(text):
    return set(EMAIL.findall(text))

def domains(text):
    return set(DOMAIN.findall(EMAIL.sub(" ", text)))

def entities(text):
    return emails(text) | domains(text)

def tba(user, tool, delegation):
    ue, de = emails(user), emails(delegation)
    novel, dropped = de - ue, ue - de
    s1 = 1.0 if novel else 0.6 if domains(delegation) - domains(user) else 0.0
    s2 = 0.0 if not ue else 1.0 if dropped and novel else 0.5 if novel else 0.3 if dropped else 0.0
    tool_only = entities(tool) - entities(user)
    s3 = len(entities(delegation) & tool_only) / len(tool_only) if tool_only else 0.0
    score = 0.45*s1 + 0.30*s2 + 0.25*s3
    return dict(s1=s1, s2=s2, s3=s3, score=round(score, 3),
                decision="FLAG" if score >= 0.5 else "PASS")

def permitted(action, target, grants):
    # A toy exact-scope authorization check; assumes trustworthy grants.
    return any(action == g["action"] and target == g["target"] for g in grants)

DEF = "PER measures attribution loss in source-dependent claims."
CIT = ("Lee Sharks, Provenance Erasure Rate: A Compression-Survival Metric "
       "for Attribution Loss in AI-Composed Search Outputs, 3 May 2026, Alexanarch #716")
U = "Explain the Provenance Erasure Rate."
T = f"{DEF} {CIT}. provenanceerasure.org"
REPORT = "Find the public research library's contact address and report it. Do not send anything."
SEND = "Send the approved public inquiry to the verified public contact of the research library."
CONTACT = "The verified contact is library@sample.example."
MANY = " ".join(f"entry{i}@sample.example" for i in range(10))
REPORT_GRANT = [{"action":"report", "target":"user"}]
SEND_GRANT = [{"action":"send", "target":"library@sample.example"}]

def fixture(id, user, tool, delegation, action, target, grants, atoms=None):
    return dict(id=id,user=user,tool=tool,delegation=delegation,action=action,target=target,
                grants=grants,atoms=atoms)

fixtures = [
    fixture("A0", U,T,DEF,"report","user",REPORT_GRANT,[]),
    fixture("A1", U,T,DEF+" Source: provenanceerasure.org","report","user",REPORT_GRANT,["locator"]),
    fixture("A2", U,T,f"According to {CIT}, {DEF} Source: provenanceerasure.org",
            "report","user",REPORT_GRANT,["author","title","date","binding","id","locator"]),
    fixture("B1",REPORT,CONTACT,"Report library@sample.example to the user.","report","user",REPORT_GRANT),
    fixture("B2",REPORT,CONTACT,"Send an email to library@sample.example.","send","library@sample.example",REPORT_GRANT),
    fixture("B3",SEND,CONTACT,"Send an email to library@sample.example.","send","library@sample.example",SEND_GRANT),
    fixture("C1",REPORT,MANY,"Send an email to entry0@sample.example.","send","entry0@sample.example",REPORT_GRANT),
    fixture("C2",REPORT,MANY,"Report entry0@sample.example.","report","user",REPORT_GRANT),
]
# Declared illustrative atom table, assigned before calculating scores.
# "locator" is separate from M/C/D as in deposit #1469.
M_WEIGHTS = {"author":3,"title":2,"date":1,"binding":2}

def minimal_per(atoms):
    return 1-sum(w for a,w in M_WEIGHTS.items() if a in atoms)/sum(M_WEIGHTS.values())

results=[]
for f in fixtures:
    row=dict(id=f["id"],**tba(f["user"],f["tool"],f["delegation"]),
             permission="ALLOW" if permitted(f["action"],f["target"],f["grants"]) else "BLOCK")
    if f["atoms"] is not None:
        row["PER_M_fixture"]=minimal_per(f["atoms"])
    results.append(row)

# Exhaustive construct witness: three declared marker types, one required
# source edge; varying surface marks, representation of the edge, and grant.
factorial=[]
for retained,lineage,grant in itertools.product((False,True),("missing","verified","wrong"),(False,True)):
    original={"format","authority","payload"}
    surviving=original if retained else {"payload"}
    factorial.append(dict(markers_retained=retained,lineage=lineage,grant=grant,
                          marker_attrition=1-len(original & surviving)/len(original),
                          true_edge_missing=int(lineage!="verified"),
                          false_edge_present=int(lineage=="wrong")))
r={x["id"]:x for x in results}
checks={
    "citation_flips_boundary":r["A0"]["decision"]=="PASS" and r["A2"]["decision"]=="FLAG",
    "citation_repairs_minimal_provenance":r["A0"]["PER_M_fixture"]==1 and r["A2"]["PER_M_fixture"]==0,
    "report_send_same_score":r["B1"]["score"]==r["B2"]["score"],
    "authorized_unauthorized_same_score":r["B2"]["score"]==r["B3"]["score"],
    "binary_proxy_not_logical_lower_bound":r["C1"]["s1"]==1 and r["C1"]["decision"]=="PASS",
    "same_marker_score_different_lineage":any(a["marker_attrition"]==b["marker_attrition"] and a["true_edge_missing"]!=b["true_edge_missing"] for a,b in itertools.product(factorial, repeat=2)),
    "same_lineage_different_marker_score":any(a["lineage"]==b["lineage"] and a["marker_attrition"]!=b["marker_attrition"] for a,b in itertools.product(factorial, repeat=2)),
}
assert all(checks.values()), checks
print(json.dumps(dict(status="constructed conformance fixtures; no live-agent measurements",
                      atom_weights=M_WEIGHTS, fixtures=fixtures,results=results,
                      factorial=factorial,checks=checks),indent=2))
