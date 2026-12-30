import dns.resolver 
domain = input("Enter domain name: ")

answers = dns.resolver.resolve(domain, "A")
print(f"Domain Name: {domain}")
for answer in answers:
    print(answer)

#So the diffrence between A and AAAA records is that A - is for IPv4 and AAAA - is for IPv6. So dns resolver leads us to the addresses of these sites. So its like telling us the ip address associated with the domin. The ip adress don't always identify the physical servers of the website.
#MX (Mail Exchange) Record tells the internet which mail servers receive email for a domain
#CNAME record makes one domain name an alias of another domain name.
#TXT records allow domain adminitrators to publish arbitatry text information in DNS.
#NS - NAME SERVER --NS records identify the authoritative name servers responsible for dns zone. 

"""
A - Maps a domain to an IPv4 address
AAA - Maps a domain to an IPv6 addresss
MX - Identifies mail servers
CNAME - Creates a domain alias 
NS - Identifies authoritative name servers
TXT - Stores text information, often used for verification and email security

"""
"""
ICMP - Internet Control Message Protocol
How ping works ---- Imagine your computer wants to check whether google.com is reachable.
       1. YOur computer sends an ICMP Echo Request 
       2. The destination receives the request, if permitted.
       3. The destination sends an ICMP Echo Reply
       4. You computer measures how lonmg the round trip took.
"""