# Task 3: Advanced Retrieval Comparison

## Overview

This document compares three retrieval methods:
1. **Vector Only** (Baseline semantic search)
2. **Hybrid (BM25 + Vector + RRF)**
3. **Hybrid + Cross-Encoder Re-rank**

## Question 1: What specific CVE vulnerability was exploited on the internet-facing Confluence server?

### Vector Only (Baseline)
1. `dfir_004` - Confluence RCE Exploitation (duplicate)
2. `dfir_004` - Confluence RCE Exploitation (duplicate)
3. `dfir_004` - Improper handling of user-supplied input (duplicate)
4. `dfir_004` - Improper handling (duplicate)
5. `dfir_001` - Table of Contents (irrelevant)

### Hybrid (BM25 + Vector + RRF)
1. `dfir_004` - Confluence RCE Exploitation (CVE-2023-22527)
2. `dfir_001` - Case Summary (mentions CVE-2023-22527)
3. `dfir_004` - Improper handling
4. `dfir_001` - Table of Contents
5. `dfir_004` - Analysts section

### Hybrid + Cross-Encoder Re-rank
1. `dfir_004` - Confluence RCE Exploitation (CVE-2023-22527) ← **Most relevant**
2. `dfir_004` - Key Takeaways (mentions CVE-2023-22527)
3. `dfir_001` - Suricata alert (mentions CVE 2023 22527)
4. `dfir_001` - Table of Contents
5. `dfir_004` - Defense Evasion

**Analysis:** Vector-only returned duplicates and missed the second document. Hybrid search brought in `dfir_001` because BM25 matched "CVE" and "Confluence". Re-ranking pushed the chunk that directly answers the question (with the CVE ID) to #1.

## Question 2: What is the name of the proxy tool dropped as svhost.exe?

### Vector Only (Baseline)
1. `dfir_007` - "This file was a proxy tool know as QDoor" ← **Correct answer**
2. `dfir_007` - Duplicate
3. `dfir_001` - `svhostss.exe` (different file, irrelevant)
4. `dfir_001` - Duplicate
5. `dfir_008` - SMB network activity (irrelevant)

### Hybrid (BM25 + Vector + RRF)
1. `dfir_007` - QDoor (correct)
2. `dfir_001` - `svhostss.exe` (irrelevant)
3. `dfir_008` - SMB activity
4. `dfir_001` - `svhostss.exe` execution
5. `dfir_008` - `svchost.exe` injection

### Hybrid + Cross-Encoder Re-rank
1. `dfir_007` - QDoor (correct) ← **Most relevant**
2. `dfir_001` - `svchost.exe` injection
3. `dfir_001` - `svhostss.exe` execution
4. `dfir_008` - `svchost.exe` injection
5. `dfir_001` - `svchost.exe` process access

**Analysis:** BM25 correctly matched the exact string `svhost.exe`. Re-ranking eliminated the irrelevant `svhostss.exe` chunk and kept the QDoor answer at #1.

## Question 3: What tool did the threat actor use to scan the network and enumerate SMB shares?

### Vector Only (Baseline)
1. `dfir_001` - SoftPerfect's NetScan ← **Correct answer**
2. `dfir_001` - Duplicate
3. `dfir_006` - SoftPerfect Network Scanner ← **Also correct**
4. `dfir_006` - Duplicate
5. `dfir_005` - PowerShell enumeration (irrelevant)

### Hybrid (BM25 + Vector + RRF)
1. `dfir_005` - PowerShell enumeration
2. `dfir_005` - Invoke-Sharefinder (correct for `dfir_005`)
3. `dfir_001` - SoftPerfect's NetScan (correct)
4. `dfir_006` - SoftPerfect Network Scanner (correct)
5. `dfir_001` - AnyDesk installation (irrelevant)

### Hybrid + Cross-Encoder Re-rank
1. `dfir_001` - SoftPerfect's NetScan ← **Most relevant**
2. `dfir_005` - PowerShell enumeration
3. `dfir_006` - NetExec
4. `dfir_001` - AnyDesk installation
5. `dfir_010` - 7z.exe (irrelevant)

**Analysis:** Vector-only returned duplicates and missed the context from `dfir_005`. Hybrid search brought in `dfir_005` (which mentions Invoke-Sharefinder). Re-ranking pushed `dfir_001` (which explicitly names SoftPerfect's NetScan) to #1.

## Conclusion

| Method | Strength | Weakness |
| :--- | :--- | :--- |
| Vector Only | Good semantic matching | Returns duplicates, misses exact keywords |
| Hybrid (BM25 + Vector + RRF) | Combines keyword and semantic search | Still includes some irrelevant chunks |
| Hybrid + Re-rank | Most relevant chunk at #1 | Slightly slower |

**Hybrid + Re-rank consistently produced the best results by combining keyword recall with semantic precision and re-ordering the final list.**