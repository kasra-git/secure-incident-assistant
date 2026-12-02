Successfully created 1526 chunks from 31 documents.
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 103/103 [00:00<00:00, 2065.44it/s]
Warning: You are sending unauthenticated requests to the HF Hub. Please set a HF_TOKEN to enable higher rate limits and faster downloads.
config.json: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 794/794 [00:00<00:00, 6.78MB/s]
model.safetensors: downloading bytes: ███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 86.0MB,  587kB/s  
model.safetensors: reconstructing file: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 90.9MB / 90.9MB, 6.28MB/s  
Loading weights: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 105/105 [00:00<00:00, 9854.16it/s]
tokenizer_config.json: 100%|████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 1.33k/1.33k [00:00<00:00, 6.90MB/s]
vocab.txt: 100%|███████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 232k/232k [00:00<00:00, 707kB/s]
tokenizer.json: 100%|█████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 711k/711k [00:00<00:00, 2.37MB/s]
special_tokens_map.json: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 132/132 [00:00<00:00, 1.20MB/s]

============================================================
QUESTION: What specific CVE vulnerability was exploited on the internet-facing Confluence server?
============================================================

--- Vector Only (Baseline) ---
1. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: Confluence RCE Exploitation

The threat actor initially gained access by exploiting a server-side template injection vulnerability (CVE-2023-22527, CV...
2. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: Confluence RCE Exploitation

The threat actor initially gained access by exploiting a server-side template injection vulnerability (CVE-2023-22527, CV...
3. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: The vulnerability arises from improper handling of user-supplied input within certain template files in Confluence. Specifically, files like confluenc...
4. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: The vulnerability arises from improper handling of user-supplied input within certain template files in Confluence. Specifically, files like confluenc...
5. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Products
Services
I:
Company
Analysts
Access DFIR Labs
Defense Evasion
Credential Access
Lateral Movement
Command and Control
Imnact
TimeLine
Get in T...

--- Hybrid (BM25 + Vector + RRF) ---
1. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: Confluence RCE Exploitation

The threat actor initially gained access by exploiting a server-side template injection vulnerability (CVE-2023-22527, CV...
2. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Confluence application:
Figure: Web server sub-processes spawned from exploitation.
Account Discovery Using DIR, WHOAMI, and NET
On the second day of ...
3. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: The vulnerability arises from improper handling of user-supplied input within certain template files in Confluence. Specifically, files like confluenc...
4. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Products
Services
I:
Company
Analysts
Access DFIR Labs
Defense Evasion
Credential Access
Lateral Movement
Command and Control
Imnact
TimeLine
Get in T...
5. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: If you would like to get an email when we publish a new report, please subscribe here.

Analysts
Analysis and reporting completed by Angelo Violetti, ...

--- Hybrid + Cross-Encoder Re-rank ---
1. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: Confluence RCE Exploitation

The threat actor initially gained access by exploiting a server-side template injection vulnerability (CVE-2023-22527, CV...
2. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: lockbit
Confluence Exploit Leads to LockBit Ransomware
February 24, 2025
Key Takeaways
The intrusion began with the exploitation of CVE-2023-22527 on ...
3. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: was released in January 2024:
ET EXPLOIT Atlassian Confluence RCE Attempt Observed
(Sid 2050543)
(CVE 2023 22527)
Logs from the server indicated that ...
4. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Products
Services
I:
Company
Analysts
Access DFIR Labs
Defense Evasion
Credential Access
Lateral Movement
Command and Control
Imnact
TimeLine
Get in T...
5. [dfir_004] Confluence Exploit Leads to LockBit Ransomware
   Excerpt: Defense Evasion
Credential Access
Discovery
Lateral Movement
Collection
Command and Control
Exfiltration
Impact
Timeline
Diamond Model
Indicators
Dete...

============================================================
QUESTION: What is the name of the proxy tool dropped as svhost.exe?
============================================================

--- Vector Only (Baseline) ---
1. [dfir_007] Fake Zoom Ends in BlackSuit Ransomware
   Excerpt: On one domain controller and a backup server the threat actor dropped a binary svhost.exe. This file was a proxy tool know as QDoor. The threat actors...
2. [dfir_007] Fake Zoom Ends in BlackSuit Ransomware
   Excerpt: On one domain controller and a backup server the threat actor dropped a binary svhost.exe. This file was a proxy tool know as QDoor. The threat actors...
3. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: observed with a different hash.
Filename
svhostss.exe
ELPACO-team.exe
ELPACO-team.exe
SHA256
Ob83f2667abff814bb724808C404396e6ad417
591165f1762a8e99ec...
4. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: observed with a different hash.
Filename
svhostss.exe
ELPACO-team.exe
ELPACO-team.exe
SHA256
Ob83f2667abff814bb724808C404396e6ad417
591165f1762a8e99ec...
5. [dfir_008] Cobalt Strike and a Pair of SOCKS Lead to LockBit Ransomware
   Excerpt: The following data illustrates SMB network activity used to transfer the proxy tools to the domain controller:



Remote service creation:



This kin...

--- Hybrid (BM25 + Vector + RRF) ---
1. [dfir_007] Fake Zoom Ends in BlackSuit Ransomware
   Excerpt: On one domain controller and a backup server the threat actor dropped a binary svhost.exe. This file was a proxy tool know as QDoor. The threat actors...
2. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: observed with a different hash.
Filename
svhostss.exe
ELPACO-team.exe
ELPACO-team.exe
SHA256
Ob83f2667abff814bb724808C404396e6ad417
591165f1762a8e99ec...
3. [dfir_008] Cobalt Strike and a Pair of SOCKS Lead to LockBit Ransomware
   Excerpt: The following data illustrates SMB network activity used to transfer the proxy tools to the domain controller:



Remote service creation:



This kin...
4. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: The Everything64.dll file was extracted using the password "7595128543001923103"
After extracting the files, the "svhostss.exe" file was executed as a...
5. [dfir_008] Cobalt Strike and a Pair of SOCKS Lead to LockBit Ransomware
   Excerpt: During this activity, process injection was observed, with the threat actor targeting legitimate processes such as svchost.exe. The injection activity...

--- Hybrid + Cross-Encoder Re-rank ---
1. [dfir_007] Fake Zoom Ends in BlackSuit Ransomware
   Excerpt: On one domain controller and a backup server the threat actor dropped a binary svhost.exe. This file was a proxy tool know as QDoor. The threat actors...
2. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: suspicious process access preceding injection.
Figure: Sysmon log: Metasploit loader accessing a svchost.exe process with full access Oxlf3fff
Near th...
3. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: The Everything64.dll file was extracted using the password "7595128543001923103"
After extracting the files, the "svhostss.exe" file was executed as a...
4. [dfir_008] Cobalt Strike and a Pair of SOCKS Lead to LockBit Ransomware
   Excerpt: During this activity, process injection was observed, with the threat actor targeting legitimate processes such as svchost.exe. The injection activity...
5. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: including tomcat9.exe, conhost.exe, mysqld.exe, java.exe, and finally svchost.exe, as evidenced by
Sysmon event ID IO logs. The granted access for eac...

============================================================
QUESTION: What tool did the threat actor use to scan the network and enumerate SMB shares?
============================================================

--- Vector Only (Baseline) ---
1. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: primary vector for the remainder Of the intrusion, the threat actor pivoted to widespread discovery.
This involved scanning the network and enumeratin...
2. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: primary vector for the remainder Of the intrusion, the threat actor pivoted to widespread discovery.
This involved scanning the network and enumeratin...
3. [dfir_006] Cat’s Got Your Files: Lynx Ransomware
   Excerpt: Immediately after logging in, the threat actor began reconnaissance using the command prompt and standard Windows utilities. They then expanded their ...
4. [dfir_006] Cat’s Got Your Files: Lynx Ransomware
   Excerpt: Immediately after logging in, the threat actor began reconnaissance using the command prompt and standard Windows utilities. They then expanded their ...
5. [dfir_005] From Bing Search to Ransomware: Bumblebee and AdaptixC2 Deliver Akira
   Excerpt: "C:\Windows\system32\taskmgr.exe" /4
systeminfo
Following that, the threat actor leveraged PowerShell to enumerate domain computers and user objects, ...

--- Hybrid (BM25 + Vector + RRF) ---
1. [dfir_005] From Bing Search to Ransomware: Bumblebee and AdaptixC2 Deliver Akira
   Excerpt: "C:\Windows\system32\taskmgr.exe" /4
systeminfo
Following that, the threat actor leveraged PowerShell to enumerate domain computers and user objects, ...
2. [dfir_005] From Bing Search to Ransomware: Bumblebee and AdaptixC2 Deliver Akira
   Excerpt: Shortly after, Invoke-Sharefinder was executed to enumerate accessible SMB shares. Invoke-ShareFinder is a reconnaissance utility designed to enumerat...
3. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: primary vector for the remainder Of the intrusion, the threat actor pivoted to widespread discovery.
This involved scanning the network and enumeratin...
4. [dfir_006] Cat’s Got Your Files: Lynx Ransomware
   Excerpt: Immediately after logging in, the threat actor began reconnaissance using the command prompt and standard Windows utilities. They then expanded their ...
5. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Products
Services
I:
Company
Analysts
Access DFIR Labs
Get in Touch
the re-installatlon Ot AnyDesk as a service (delivered via the Metasploit C2) for ...

--- Hybrid + Cross-Encoder Re-rank ---
1. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: primary vector for the remainder Of the intrusion, the threat actor pivoted to widespread discovery.
This involved scanning the network and enumeratin...
2. [dfir_005] From Bing Search to Ransomware: Bumblebee and AdaptixC2 Deliver Akira
   Excerpt: "C:\Windows\system32\taskmgr.exe" /4
systeminfo
Following that, the threat actor leveraged PowerShell to enumerate domain computers and user objects, ...
3. [dfir_006] Cat’s Got Your Files: Lynx Ransomware
   Excerpt: The threat actor then downloaded the network service exploitation tool Netexec via Microsoft Edge.


NetExec was then executed with the following comm...
4. [dfir_001] Another Confluence Bites the Dust: Falling to ELPACO-team Ransomware
   Excerpt: Products
Services
I:
Company
Analysts
Access DFIR Labs
Get in Touch
the re-installatlon Ot AnyDesk as a service (delivered via the Metasploit C2) for ...
5. [dfir_010] From a Single Click: How Lunar Spider Enabled a Near Two-Month Intrusion
   Excerpt: "7z.exe" a -mx1 -r0 adflogs.zip adflogs
The threat actor returned 28 days after the initial access to run a final round of network scanning discovery....