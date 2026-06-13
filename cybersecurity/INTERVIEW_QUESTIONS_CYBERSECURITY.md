# TOP 50 CYBER SECURITY INTERVIEW QUESTIONS - ANSWERS

## Q1: What is cybersecurity and why is it important?
Cybersecurity is the practice of protecting systems, networks, programs, and data from digital attacks. It's important because cyber attacks can lead to data theft, financial loss, reputation damage, operational disruption, and regulatory penalties. With increasing digital transformation, every organization needs cybersecurity to protect assets and maintain trust.

## Q2: What's the difference between a threat, a vulnerability, and a risk?
- **Threat:** A potential danger that could exploit a vulnerability (e.g., hacker, malware, natural disaster)
- **Vulnerability:** A weakness in a system that can be exploited (e.g., unpatched software, weak passwords)
- **Risk:** The potential for loss when a threat exploits a vulnerability. Risk = Threat × Vulnerability × Impact

## Q3: Define CIA triad (Confidentiality, Integrity, Availability).
- **Confidentiality:** Ensuring data is accessible only to authorized individuals (encryption, access controls)
- **Integrity:** Ensuring data is accurate and hasn't been tampered with (hashing, digital signatures)
- **Availability:** Ensuring systems and data are accessible when needed (redundancy, DDoS protection)

## Q4: What is the difference between IDS and IPS?
- **IDS (Intrusion Detection System):** Monitors network traffic and alerts on suspicious activity. Passive — only detects and alerts.
- **IPS (Intrusion Prevention System):** Monitors and actively blocks/prevents detected threats. Inline — can drop packets and block connections.

## Q5: What is the difference between symmetric and asymmetric encryption?
- **Symmetric:** Uses one key for both encryption and decryption (AES, DES, 3DES). Fast but key distribution is challenging.
- **Asymmetric:** Uses a public key for encryption and private key for decryption (RSA, ECC). Solves key distribution problem but slower.

## Q6: What is the principle of least privilege?
Users and systems should have only the minimum permissions necessary to perform their tasks. This limits the damage from accidents, errors, or malicious actions. Example: A database user used for reading reports should only have SELECT permission, not DROP TABLE.

## Q7: Explain the difference between hashing and encryption.
- **Hashing:** One-way function that converts data to a fixed-length string. Cannot be reversed. Used for integrity verification (SHA-256, MD5, bcrypt).
- **Encryption:** Two-way function that converts data to ciphertext using a key. Can be reversed (decrypted) with the correct key (AES, RSA).

## Q8: What is two-factor authentication (2FA) and how does it work?
2FA requires two different authentication factors:
1. **Something you know:** Password or PIN
2. **Something you have:** Phone (SMS/OTP), hardware token, smart card
3. **Something you are:** Biometrics (fingerprint, face)

Even if a password is compromised, the attacker still needs the second factor.

## Q9: What is the difference between black hat, white hat, and grey hat hackers?
- **Black hat:** Malicious hackers who exploit systems for personal gain or harm
- **White hat:** Ethical hackers who test security with permission to improve defenses
- **Grey hat:** Hackers who may violate laws/ethics but without malicious intent; often disclose vulnerabilities without permission

## Q10: What are some common cyber attack vectors?
- Phishing emails
- Malware (viruses, ransomware, trojans)
- SQL Injection
- Cross-Site Scripting (XSS)
- Man-in-the-Middle (MITM) attacks
- DDoS attacks
- Brute force attacks
- Social engineering
- Zero-day exploits
- Supply chain attacks

## Q11: What is a firewall and how does it works?
A firewall is a network security device that monitors and filters incoming/outgoing network traffic based on predefined security rules. It acts as a barrier between trusted internal networks and untrusted external networks.

**Types:** Packet filtering, stateful inspection, next-generation (NGFW), Web Application Firewall (WAF), proxy firewall.

## Q12: What is a DMZ in network security?
DMZ (Demilitarized Zone) is a separate network segment that sits between the internal network and the internet. It hosts public-facing services (web servers, mail servers) so that external traffic doesn't directly access the internal network. If a DMZ server is compromised, the internal network remains protected.

## Q13: What are the different types of firewalls?
1. **Packet-filtering firewall:** Filters based on IP/port/rules
2. **Stateful inspection firewall:** Tracks connection states
3. **Circuit-level gateway:** Monitors TCP handshakes
4. **Application-level gateway (proxy):** Inspects application-layer traffic
5. **Next-generation firewall (NGFW):** Deep packet inspection, IPS, application awareness
6. **Web Application Firewall (WAF):** Protects web applications from HTTP attacks

## Q14: What is port scanning and how is it used in cyber attacks?
Port scanning identifies open ports and services running on a target system. Attackers use it to:
- Discover running services and their versions
- Identify potential vulnerabilities
- Map the network topology
- Plan targeted attacks

**Tools:** Nmap, Masscan, Zenmap
**Countermeasures:** Firewall rules, port knocking, IDS/IPS, close unnecessary ports

## Q15: What is ARP poisoning and how can it be prevented?
ARP (Address Resolution Protocol) poisoning is an attack where an attacker sends falsified ARP messages on a local network, linking their MAC address with the IP of a legitimate device. This allows interception of traffic (MITM).

**Prevention:** Static ARP entries, ARP spoofing detection tools, Dynamic ARP Inspection (DAI), network segmentation, 802.1X authentication.

## Q16: What are TCP and UDP? How do they differ?
- **TCP (Transmission Control Protocol):** Connection-oriented, reliable, guarantees delivery and order. Used for web (HTTP), email (SMTP), file transfer (FTP).
- **UDP (User Datagram Protocol):** Connectionless, unreliable but faster, no guarantee of delivery. Used for streaming, DNS, gaming, VoIP.

**Security context:** TCP is vulnerable to SYN flood attacks; UDP is vulnerable to amplification attacks.

## Q17: What is VPN and how does it ensure secure communication?
VPN (Virtual Private Network) creates an encrypted tunnel between the user's device and a remote server. It ensures:
- **Confidentiality:** Encryption prevents eavesdropping
- **Integrity:** Data can't be modified in transit
- **Authentication:** Verifies both parties' identities
- **Anonymity:** Hides user's real IP address

**Protocols:** IPsec, OpenVPN, WireGuard, L2TP, PPTP (insecure)

## Q18: What is MAC flooding?
MAC flooding is an attack on network switches where the attacker sends many frames with different source MAC addresses to fill the CAM (Content Addressable Memory) table. When the table is full, the switch acts like a hub and broadcasts all traffic to all ports, allowing the attacker to sniff traffic.

**Prevention:** Port security, limit MAC addresses per port, 802.1X authentication.

## Q19: How do you secure a Wi-Fi network?
1. Use WPA3 encryption (or WPA2-AES minimum)
2. Change default router credentials
3. Use strong, unique passwords
4. Disable WPS
5. Hide SSID (optional, security through obscurity)
6. Enable MAC address filtering
7. Use a separate guest network
8. Keep firmware updated
9. Disable remote management
10. Use VPN for sensitive communications

## Q20: What are the roles of SSL/TLS in network security?
- **Encryption:** Encrypts data in transit between client and server
- **Authentication:** Verifies server identity via certificates
- **Integrity:** Ensures data isn't modified in transit
- **Perfect Forward Secrecy:** Each session uses unique keys

**Warning:** Users should look for HTTPS padlock and valid certificates.

## Q21: What is OS hardening? Name a few techniques.
OS hardening reduces the attack surface of an operating system.

**Techniques:**
- Remove/disable unnecessary services and ports
- Apply security patches regularly
- Configure proper file permissions
- Enable and configure firewall
- Implement least privilege access
- Disable default accounts
- Enable auditing and logging
- Use security baselines (CIS benchmarks)

## Q22: What is a rootkit and how does it work?
A rootkit is malicious software that provides privileged (root) access to a system while hiding its presence. It can modify system files, kernel modules, or boot records to evade detection.

**Types:** Kernel-level, user-level, bootkit, firmware, hypervisor-level

**Detection:** Memory dumps, integrity checking, behavioral analysis, specialized anti-rootkit tools

## Q23: What is patch management and why is it important?
Patch management is the process of identifying, testing, and applying software updates to fix vulnerabilities.

**Why important:**
- Fixes known security vulnerabilities
- Prevents exploitation of disclosed CVEs
- Improves system stability and performance
- Compliance requirements (PCI-DSS, HIPAA, etc.)

**Process:** Identify → Assure → Test → Deploy → Verify → Document

## Q24: How do you secure a Linux server?
1. Keep system updated (apt update/upgrade)
2. Configure firewall (ufw/iptables/nftables)
3. Disable root SSH login, use SSH keys
4. Remove unnecessary services
5. Implement fail2ban for brute-force protection
6. Set proper file permissions
7. Enable SELinux or AppArmor
8. Configure logging and monitoring
9. Use strong passwords and 2FA
10. Regular security audits (Lynis, OpenSCAP)

## Q25: What is privilege escalation and how can it be prevented?
Privilege escalation is when an attacker gains higher-level permissions than intended.

**Types:**
- **Horizontal:** Accessing another user's privileges at the same level
- **Vertical:** Gaining admin/root privileges from a normal user

**Prevention:**
- Principle of least privilege
- Regular patching
- Proper access controls
- Monitor for suspicious activity
- Remove SUID binaries
- Use mandatory access controls (SELinux)

## Q26: What are some tools to monitor system logs and detect anomalies?
- **Linux:** syslog, journalctl, auditd, OSSEC, Wazuh, AIDE
- **Windows:** Event Viewer, Sysmon, Windows Event Forwarding
- **SIEM:** Splunk, ELK Stack, QRadar, Microsoft Sentinel
- **Open source:** Graylog, Logzilla, Grafana Loki

## Q27: What is the Windows Security Event Log and what are key events?
Windows Event Log records system, security, and application events.

**Key event IDs to monitor:**
- **4624:** Successful logon
- **4625:** Failed logon (brute force indicator)
- **4672:** Special privileges assigned to new logon
- **4720:** User account created
- **4726:** User account deleted
- **4732:** Member added to security-enabled group
- **7045:** New service installed
- **1102:** Audit log cleared

## Q28: What are secure coding practices to prevent vulnerabilities?
1. Input validation and sanitization
2. Parameterized queries (prevent SQLi)
3. Output encoding (prevent XSS)
4. Principle of least privilege
5. Error handling (don't leak internals)
6. Use of well-tested libraries
7. Code reviews and static analysis
8. Dependency management
9. Secure configuration
10. Regular security testing

## Q29: What is sandboxing in cybersecurity?
Sandboxing is isolating programs or code in a controlled environment to test them safely without affecting the host system. If malicious code executes in a sandbox, the damage is contained.

**Use cases:** Malware analysis, testing suspicious files, browser tabs, mobile apps, CI/CD pipelines.

## Q30: How would you protect an application from SQL Injection?
- Use parameterized queries / prepared statements
- Use ORM frameworks (SQLAlchemy, Hibernate)
- Input validation and whitelist approach
- Principle of least privilege for DB accounts
- Web Application Firewall (WAF)
- Regular security testing (SAST/DAST)
- Avoid dynamic SQL queries
- Escape special characters as additional defense

## Q31: What is a zero-day vulnerability?
A zero-day vulnerability is a software vulnerability that is unknown to the vendor and has no patch available. Attackers exploit it before developers can fix it. The name comes from the fact that developers have had "zero days" to address the issue.

**Mitigation:** Defense in depth, intrusion prevention systems, behavioral analysis, regular patching, application whitelisting.

## Q32: What is ransomware? How do you prevent it?
Ransomware is malware that encrypts victim's files and demands payment for the decryption key.

**Prevention:**
- Regular backups (3-2-1 rule: 3 copies, 2 media types, 1 offsite)
- Keep systems updated
- Email filtering and anti-phishing
- Endpoint protection (EDR)
- Network segmentation
- User awareness training
- Disable macros in Office documents
- Implement application whitelisting

## Q33: What is a man-in-the-middle (MITM) attack?
MITM attack occurs when an attacker secretly intercepts and possibly alters communications between two parties who believe they're communicating directly.

**Types:** ARP spoofing, DNS spoofing, SSL stripping, Wi-Fi eavesdropping, email hijacking

**Prevention:** HTTPS/TLS, certificate pinning, VPN, mutual authentication, HSTS, DNSSEC

## Q34: What is Cross-Site Scripting (XSS)?
XSS injects malicious scripts into web pages viewed by other users.

**Types:**
- **Stored XSS:** Malicious script stored on server (database), served to all users
- **Reflected XSS:** Malicious script in URL parameter, reflected in response
- **DOM-based XSS:** Vulnerability in client-side JavaScript

**Prevention:** Output encoding, Content Security Policy (CSP), input validation, HttpOnly cookies

## Q35: What is a buffer overflow attack?
Buffer overflow occurs when a program writes more data to a buffer than it can hold, overwriting adjacent memory. Attackers exploit this to execute arbitrary code.

**Types:** Stack-based, heap-based

**Prevention:** Bounds checking, ASLR, DEP/NX bit, stack canaries, safe programming languages, static analysis

## Q36: What are DDoS attacks and how can they be mitigated?
DDoS (Distributed Denial of Service) overwhelms a target with traffic from multiple sources to make it unavailable.

**Types:** Volumetric (UDP flood), SYN flood, HTTP flood, Slowloris, application-layer

**Mitigation:**
- CDN and DDoS protection services (Cloudflare, AWS Shield)
- Rate limiting
- Traffic filtering and blackholing
- Anycast network distribution
- Web Application Firewall
- Overprovisioning bandwidth

## Q37: What is phishing and how do you defend against it?
Phishing is a social engineering attack that tricks users into revealing sensitive information through deceptive emails, websites, or messages.

**Types:** Email phishing, spear phishing, whaling, smishing (SMS), vishing (voice)

**Defense:**
- User awareness training and phishing simulations
- Email filtering (SPF, DKIM, DMARC)
- Multi-factor authentication
- URL filtering
- Report phishing buttons
- Browser warnings for suspicious sites

## Q38: What is session hijacking?
Session hijacking is when an attacker steals a valid session token/cookie to impersonate a user.

**Types:** Session fixation, sidejacking (packet sniffing), XSS-based token theft, MITM

**Prevention:** HTTPS only, Secure/HttpOnly cookie flags, short session timeouts, regenerate session IDs after login, IP binding

## Q39: What is a botnet?
A botnet is a network of compromised devices (bots/zombies) controlled by an attacker (botmaster) through a command-and-control (C2) server. Used for DDoS, spam, crypto-mining, data theft.

**Examples:** Mirai (IoT botnet), Emotet, Trickbot

**Prevention:** Keep devices updated, use strong passwords, network monitoring, malware protection

## Q40: What are common indicators of compromise (IoCs)?
- Unusual outbound network traffic
- Anomalies in privileged user activity
- Geographical anomalies
- Log-in red flags (failed attempts, unusual times)
- Large database reads
- Unusual DNS requests
- Unexpected system.isfile changes
- Unexpected patching
- Signs of DDoS
- Suspicious registry or system file changes
- Known malicious file hashes (MD5, SHA-256)

## Q41: What are the top OWASP vulnerabilities?
OWASP Top 10 (2021):
1. **A01: Broken Access Control** - Improper enforcement of access restrictions
2. **A02: Cryptographic Failures** - Inadequate protection of data in transit/rest
3. **A03: Injection** - SQL, OS, LDAP injection, XSS
4. **A04: Insecure Design** - Fundamental design flaws
5. **A05: Security Misconfiguration** - Default configs, incomplete setup
6. **A06: Vulnerable and Outdated Components** - Unpatched libraries/frameworks
7. **A07: Identification and Authentication Failures** - Weak auth mechanisms
8. **A08: Software and Data Integrity Failures** - CI/CD pipeline attacks, unsigned updates
9. **A09: Security Logging and Monitoring Failures** - Insufficient logging
10. **A10: Server-Side Request Forgery (SSRF)** - Forcing server to make unintended requests

## Q42: What is penetration testing? How is it different from vulnerability scanning?
**Penetration testing:** Simulates a real-world attack to identify and exploit vulnerabilities, assess impact, and test defenses. Manual + automated. Provides evidence of exploitation.

**Vulnerability scanning:** Automated scanning for known vulnerabilities (CVEs). Identifies potential weaknesses but doesn't exploit them.

**Key difference:** Pentesting goes further by actually exploiting vulnerabilities to demonstrate real impact.

## Q43: What tools do you use for penetration testing?
- **Reconnaissance:** Nmap, Recon-ng, theHarvester, Shodan
- **Vulnerability Scanning:** Nessus, OpenVAS, Nikto
- **Exploitation:** Metasploit, Cobalt Strike, SQLmap
- **Web App Testing:** Burp Suite, OWASP ZAP, DirBuster
- **Password Cracking:** Hashcat, John the Ripper, Hydra
- **Wireless:** Aircrack-ng, Kismet
- **Post-exploitation:** Mimikatz, BloodHound, Empire

## Q44: What is Wireshark and how is it used in cybersecurity?
Wireshark is a network protocol analyzer that captures and inspects network traffic in real-time.

**Security uses:**
- Analyze suspicious network traffic
- Detect malware communication (C2 traffic)
- Identify data exfiltration
- Troubleshoot security incidents
- Forensic analysis of captured packets
- Identify unauthorized protocols or services
- Analyze DDoS traffic patterns

## Q45: What is Metasploit and how does it work?
Metasploit is an open-source penetration testing framework that provides:
- **Exploits:** Code that takes advantage of vulnerabilities
- **Payloads:** Code that runs after exploitation (reverse shell, Meterpreter)
- **Auxiliary modules:** Scanners, fuzzers, sniffers
- **Encoders:** Obfuscate payloads to evade detection

**Workflow:** Information gathering → Vulnerability identification → Select exploit → Choose payload → Launch attack → Post-exploitation

## Q46: What is Nmap and what are its common use cases?
Nmap (Network Mapper) is an open-source tool for network discovery and security auditing.

**Common uses:**
- Host discovery (ping scans)
- Port scanning (TCP/UDP)
- Service/version detection (-sV)
- OS fingerprinting (-O)
- Script scanning (NSE scripts)
- Firewall/IDS evasion techniques
- Network inventory and compliance auditing

## Q47: What is the difference between static and dynamic code analysis?
- **Static Analysis (SAST):** Analyzes source code without executing it. Finds vulnerabilities early in development. Examples: SonarQube, Checkmarx, Fortify.
- **Dynamic Analysis (DAST):** Analyzes running application by sending requests and analyzing responses. Finds runtime vulnerabilities. Examples: OWASP ZAP, Burp Suite.

**Best practice:** Use both — SAST in development, DAST in staging/production.

## Q48: What is a SIEM system?
SIEM (Security Information and Event Management) collects, aggregates, and analyzes security logs from across an organization.

**Functions:** Log collection → Correlation → Alerting → Dashboards → Forensics → Compliance reporting

**Examples:** Splunk, IBM QRadar, Microsoft Sentinel, Elastic SIEM, LogRhythm

## Q49: What is threat hunting?
Threat hunting is the proactive search for threats that evade existing security controls. Unlike reactive security (waiting for alerts), threat hunters actively look for indicators of compromise using hypothesis-driven investigation.

**Process:** Hypothesis → Data collection → Investigation → Findings → Response

**Techniques:** IOC sweeps, behavioral analysis, anomaly detection, data analytics

## Q50: What's the purpose of an incident response plan?
An incident response plan provides a structured approach to handling security incidents.

**NIST framework phases:**
1. **Preparation:** Create plan, train team, have tools ready
2. **Detection & Analysis:** Identify and classify incidents
3. **Containment:** Prevent further damage (short-term and long-term)
4. **Eradication:** Remove the threat from the environment
5. **Recovery:** Restore systems to normal operation
6. **Lessons Learned:** Document and improve for next time

**Purpose:** Minimize damage, reduce recovery time, preserve evidence, comply with regulations, improve future response.
