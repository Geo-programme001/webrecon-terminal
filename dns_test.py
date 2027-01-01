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

"""
TraceRoute -- when sending a packet from a machine to a website, the packet doesn't travel directly to the website. It passes through several network devices called routers(hops).
Traceroute helps discover those hops along the route. 
How does it work 
Uses a mechanism involving TTL(Time to Live)
1. Sends a packet with TTL = 1
2. The first router decrease TTL to zero and normally sends back an ICMP Time Exceeded message.
3. Sends another packet with TTL = 2
4. The second router responds when the TTL expires.
5. Repeats with increasing TTL values until the destination is reached or a limit is reached.
This reveals the router, one hop at a time.

traceroute -m 12 google.com #On linux machines.
-m 12 limits the max number of hops to 12.
tracert -h 12 google.com  #On windows machine
"""

"""
arp- Address Resolution Protocol -- its job is to help a device discover the mac address associateed with an IPv4 address on the local network.
How does it work
Suppose a laptop wants to communicate with a phone with a gateway of 10.206.180.1
1. Your laptop checks its ARP/neighbour cache.
2. If it doesn't know the MAC address, it broadcasts an ARP Request.
3. The device owning that IP responds with an ARP Reply
4. Your laptop learn the IP-to-MAC  mapping and stores it temporarily.

"""