import socket
import subprocess

hostname = socket.gethostname ( )
print (f"Device hostname: {hostname}")

client = socket.socket (socket.AF_INET, 
socket.SOCK_DGRAM)
client.connect (("8.8.8.8", 80))
local_ip = client.getsockname ( ) [0]
client.close ( )
print (f"Local IP address: {local_ip}")

result = subprocess.run (["ping", "-c", "4",
"8.8.8.8"], capture_output = True,
text = True)
print (result.stdout)

ping_lines = result.stdout.splitlines ()
rtt_info = ping_lines[-1]
rtt_values = rtt_info.split ("=")[1].strip ( ).split ("/")
average_latency = rtt_values[1]
packet_info = ping_lines[-2].split (",")
packet_sent = packet_info[0].split ( )[0]
packet_received = packet_info[1].split( )[0]

print ("Packets Sent:", packet_sent)
print ("Packets Received:", packet_received)
packet_loss = int(packet_sent) - int(packet_received)
print ("Packets Lost:", packet_loss)
loss_info = packet_info[2]
loss_info = loss_info.strip ( )
loss_percentage = loss_info.split ( )[0]
print ("Packet Loss:",loss_percentage)
print ("Average Latency:", average_latency, "ms")

if result.stderr.strip ( ):
 print ("Error:", result.stderr.strip ( ))
print ("Return code:", result.returncode)

if result.returncode == 0:
 print ("Network is reachable!")
elif result.returncode == 1:
 print ("Network did not respond!")
else:
 print ("Network is unreachable")


print ("\n-----DNS DIAGNOSTICS-----")
domains = ["google.com", "youtube.com",
"github.com"]
dns_success = 0
dns_failed = 0

for domain in domains:
 try:
  dns_result = socket.gethostbyname (domain)
  dns_success += 1
  print ("Domain:", domain)
  print ("Resolved IP:", dns_result)
  print ("DNS status: Successful")
  print ( )
 except socket.gaierror:
  dns_failed += 1
  print ("DNS lookup failed:", domain)
  print ("DNS status: Failed")
  print ( )


print ("\n-----INTERNET CONNECTIVITY-----")

try:
 connection = socket.create_connection(("8.8.8.8", 53), timeout = 5)
 print ("Internet status: Connected")
 connection.close ( )
except OSError:
 print ("Internet status: Disconnected")


print ("\n-----NETWORK QUALITY REPORT-----")
print ("Packet Loss:", loss_percentage)
print ("Average Latency:", average_latency, "ms")
print ("Successful DNS lookups:", dns_success)
print ("Failed DNS lookups:", dns_failed)

if float(loss_percentage.replace ("%", "")) > 5:
 network_quality = "Poor"
elif float(average_latency) > 150:
 network_quality = "Fair"
elif float(average_latency) > 80:
 network_quality = "Good"
else:
 network_quality = "Excellent"
print ("Network Quality:", network_quality)
