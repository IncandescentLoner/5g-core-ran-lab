import argparse,ipaddress
p=argparse.ArgumentParser();p.add_argument('log');a=p.parse_args()
s=open(a.log).read().lower()
for label,terms in {'Registration':['registration accept','registration complete'],'PDU session':['pdu session establishment accept','pdu session established'],'User plane':['ping reply','bytes from']}.items(): print(label,':', 'evidence found' if any(t in s for t in terms) else 'not observed')
