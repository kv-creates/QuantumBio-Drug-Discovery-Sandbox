import csv,random
def run(root):
 random.seed(4);rows=[]
 for i in range(20):
  stability=random.random();solubility=random.random();toxicity=random.random();score=stability*.4+solubility*.35+(1-toxicity)*.25;rows.append({'candidate':f'M{i+1:03}','stability':round(stability,3),'solubility':round(solubility,3),'toxicity':round(toxicity,3),'priority':round(score,3)})
 rows.sort(key=lambda x:-x['priority']);p=root/'artifacts/molecule_candidates.csv';p.parent.mkdir(exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 return p
