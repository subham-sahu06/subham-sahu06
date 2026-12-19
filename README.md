<!-- Red pixel terminal README. Cards in assets/terminal are rebuilt daily by .github/workflows/terminal-readme.yml -->
<p align="center"><img src="assets/terminal/header.svg" alt="Subham Sahu, AI and ML engineer in the making and open-source maintainer, Berhampur, Odisha" width="100%"/></p>

<p align="center"><img src="assets/terminal/about.svg" alt="About: ICMIB 2026 paper 394, KWoC 2026 mentor for AuralisOS, OpenPrinting legacy-drivers maintainer, CSE AI and ML student at NIST University" width="100%"/></p>

<p align="center"><img src="assets/terminal/stack.svg" alt="Stack: Python, C, C++, Java, JavaScript, PyTorch, OpenCV, FastAPI, PostgreSQL, ROS 2, ONNX, Linux, Git, Docker, Bash" width="100%"/></p>

<p align="center"><img src="assets/terminal/stats.svg" alt="GitHub stats and top languages" width="100%"/></p>

<p align="center"><img src="assets/terminal/streak.svg" alt="Contribution calendar and streak" width="100%"/></p>

<p align="center"><img src="assets/terminal/projects.svg" alt="Pinned projects" width="100%"/></p>

<!-- ===================== OPEN SOURCE ===================== -->
<h3><img src="https://img.shields.io/badge/■-FF3B3B?style=flat-square" height="14"/> open-source <sub><code>gh pr list --author @me --state merged</code></sub></h3>

<!-- OSS-CONTRIBUTIONS:START -->
<p align="center">
  <img src="https://img.shields.io/badge/Pull%20requests-28-39D353?style=for-the-badge&labelColor=0d1117&logo=github&logoColor=39D353" alt="Pull requests 28" />
  <img src="https://img.shields.io/badge/Merged-27-39D353?style=for-the-badge&labelColor=0d1117&logo=git&logoColor=39D353" alt="Merged 27" />
  <img src="https://img.shields.io/badge/In%20review-1-26A641?style=for-the-badge&labelColor=0d1117&logo=githubactions&logoColor=39D353" alt="In review 1" />
  <img src="https://img.shields.io/badge/Organizations-3-39D353?style=for-the-badge&labelColor=0d1117&logo=opensourceinitiative&logoColor=39D353" alt="Organizations 3" />
  <img src="https://img.shields.io/badge/Repositories-7-39D353?style=for-the-badge&labelColor=0d1117" alt="Repositories 7" />
</p>

<p align="center"><sub>Click an organization to see its pull requests</sub></p>

<details>
<summary><h3><img src="https://github.com/OpenPrinting.png?size=64" width="36" height="36" align="center" alt="" /> OpenPrinting <sub>· The Linux Foundation</sub></h3> &nbsp; <img src="https://img.shields.io/badge/18%20PRs-39D353?style=for-the-badge&labelColor=0d1117" alt="18 PRs" /> <img src="https://img.shields.io/badge/18%20merged-238636?style=for-the-badge&labelColor=0d1117" alt="18 merged" /></summary>
<br/>

<table>
<tr><th>Repository</th><th>Contribution</th><th>Status</th></tr>
<tr>
<td rowspan="1" valign="top"><a href="https://github.com/OpenPrinting/cups"><b>cups</b></a><br/><sub>1 PR</sub></td>
<td><a href="https://github.com/OpenPrinting/cups/pull/1829">#1829</a>: Fixed <code>_ppdCreateFromIPP()</code> for printers that report media sizes without a PPD name (e.g. <code>jpn_chou2</code>): a crash on 2.4.x and empty PageSize names on master. Reviewed by CUPS lead Michael Sweet (C, fixes #1828)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td rowspan="4" valign="top"><a href="https://github.com/OpenPrinting/cpdb-libs"><b>cpdb-libs</b></a><br/><sub>4 PRs</sub></td>
<td><a href="https://github.com/OpenPrinting/cpdb-libs/pull/110">#110</a>: Fixed printer pickles working only once: reproduced the bug, traced it to the backend's <code>replace</code> handling, and made <code>cpdbResurrectPrinterFromFile()</code> re-register with the backend, so pickles survive backend restarts (C, fixes #94)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/cpdb-libs/pull/107">#107</a>: Fixed a double free of <code>service_name</code> in <code>cpdbResurrectPrinterFromFile()</code>, found and verified with Valgrind (C)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/cpdb-libs/pull/109">#109</a>: Fixed the cppcheck CI failure (<code>nullPointerOutOfMemory</code>) that broke every new PR, by checking the <code>malloc()</code> result in <code>cpdbUnpackStringArray()</code> (C)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/cpdb-libs/pull/108">#108</a>: Jobs printed with <code>cpdbPrintFile()</code> showed up as "untitled document"; now the file name is used as the job title (C)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td rowspan="3" valign="top"><a href="https://github.com/OpenPrinting/cups-snap"><b>cups-snap</b></a><br/><sub>3 PRs</sub></td>
<td><a href="https://github.com/OpenPrinting/cups-snap/pull/43">#43</a>: Removed echoed temporary queues from the system's CUPS, so <code>cups-proxyd</code> no longer leaves orphaned loopback queues on the host (C, fixes #39)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/cups-snap/pull/41">#41</a>: Fixed truncation of long system queue names by replacing a fixed 32-byte buffer with <code>HTTP_MAX_URI</code> in <code>cups-proxyd</code> (C)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/cups-snap/pull/44">#44</a>: Made the CI sandbox test print the <code>[Job ...]</code> lines of error_log, so the real cause of filter failures shows up (requested by the maintainer in #43)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td rowspan="7" valign="top"><a href="https://github.com/OpenPrinting/legacy-drivers"><b>legacy-drivers</b></a><br/><sub>7 PRs</sub></td>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/30">#30</a>: Preserved the Mitsubishi CP50 Ghostscript driver from Ghostscript 9.22, with provenance, license notes and tested build instructions (fixes #26)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/31">#31</a>: Preserved the IBM Omni driver from Ghostscript 9.20, with provenance, license notes and build test results on 9.19 and 9.20 (fixes #27)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/33">#33</a>: Preserved the dmprt dot matrix printer driver from Ghostscript 9.52, with provenance, license notes and build test results (fixes #25)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/39">#39</a>: Preserved the <code>xes</code>, <code>oki4w</code> and <code>ln03</code> Ghostscript contrib drivers (8 devices) from Ghostscript 10.07.1, with provenance, Foomatic PPD sources and build test results (Priority 1, first batch of #35)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/34">#34</a>: Preserved four drivers found in foomatic-db (lbp660, c2070, ml85p, lpstyl), recovered from the Wayback Machine, with provenance, license notes and build test results</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/38">#38</a>: Add pentaxpj and pocketjet drivers for the Pentax PocketJet from the OpenPrinting download space</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/legacy-drivers/pull/37">#37</a>: Add dplix driver for the Dell 3010cn from the OpenPrinting download space</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td rowspan="3" valign="top"><a href="https://github.com/OpenPrinting/openprinting.github.io"><b>openprinting.github.io</b></a><br/><sub>3 PRs</sub></td>
<td><a href="https://github.com/rue19/openprinting.github.io/pull/1">#1</a>: Square logo boxes, &quot;All sponsors / Become a sponsor&quot; links and a names-only Supporter tier for the new data-driven sponsors pages, asked for by Till Kamppeter in <a href="https://github.com/OpenPrinting/openprinting.github.io/pull/260">#260</a> (TypeScript, Next.js)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/rue19/openprinting.github.io/pull/2">#2</a>: Added a <code>logo_shape</code> field so banner logos like the Sovereign Tech Agency wordmark stay readable, and moved STA up to the Diamond tier, from Till's review of <a href="https://github.com/OpenPrinting/openprinting.github.io/pull/260">#260</a> (TypeScript, with tests)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/OpenPrinting/openprinting.github.io/pull/266">#266</a>: Sponsors: keep payment amounts out of the published pages</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
</table>
</details>

<details>
<summary><h3>🧩 AuralisOS <sub>· Alpine-based Linux OS</sub></h3> &nbsp; <img src="https://img.shields.io/badge/1%20PR-39D353?style=for-the-badge&labelColor=0d1117" alt="1 PR" /> <img src="https://img.shields.io/badge/1%20merged-238636?style=for-the-badge&labelColor=0d1117" alt="1 merged" /></summary>
<br/>

<table>
<tr><th>Repository</th><th>Contribution</th><th>Status</th></tr>
<tr>
<td rowspan="1" valign="top"><a href="https://github.com/Swatikantamishra8/AuralisOS"><b>AuralisOS</b></a><br/><sub>1 PR</sub></td>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/7">#7</a>: Tested the VM ISO in QEMU/KVM and fixed 8 issues in separate commits: zram swap was never created (<code>150%: bad number</code>), <code>binfmt_misc</code> was not mounted so .exe and .dmg files never reached the router, iwd did not start, the router prompt defaulted to Yes, VirtualBox detection matched every machine, and two boot errors (Shell, Go)</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
</table>
</details>

<details>
<summary><h3>🧩 Swatikantamishra8</h3> &nbsp; <img src="https://img.shields.io/badge/9%20PRs-39D353?style=for-the-badge&labelColor=0d1117" alt="9 PRs" /> <img src="https://img.shields.io/badge/8%20merged-238636?style=for-the-badge&labelColor=0d1117" alt="8 merged" /> <img src="https://img.shields.io/badge/1%20in%20review-D29922?style=for-the-badge&labelColor=0d1117" alt="1 in review" /></summary>
<br/>

<table>
<tr><th>Repository</th><th>Contribution</th><th>Status</th></tr>
<tr>
<td rowspan="9" valign="top"><a href="https://github.com/Swatikantamishra8/AuralisOS"><b>AuralisOS</b></a><br/><sub>9 PRs</sub></td>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/103">#103</a>: ci(lint): fix the ShellCheck action version so the job actually runs</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/59">#59</a>: fix(store,hydrate): verify SHA-256 of downloads and show the real install status</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/51">#51</a>: fix(debian): detect VirtualBox correctly in auralis-session</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/49">#49</a>: docs: add beginner contribution guide for KWoC 2026</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/18">#18</a>: docs: add diagrams to the README and split build commands into steps</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/17">#17</a>: docs: use the AuralisOS Discord server as the community channel</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/9">#9</a>: docs: add contributing guide, issue and PR templates, KWoC 2026 section</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/8">#8</a>: Add MIT license</td>
<td><img src="https://img.shields.io/badge/Merged-39D353?style=flat-square&logo=github&logoColor=0d1117" alt="Merged" /></td>
</tr>
<tr>
<td><a href="https://github.com/Swatikantamishra8/AuralisOS/pull/62">#62</a>: fix(store): run auralis-hydrate asynchronously so the UI never freezes</td>
<td><img src="https://img.shields.io/badge/In%20Review-0d1117?style=flat-square&logo=github&logoColor=26A641" alt="In review" /></td>
</tr>
</table>
</details>

<!-- OSS-CONTRIBUTIONS:END -->


<p align="center">
  <a href="https://www.linkedin.com/in/subham-sahu-58164130b"><img src="https://img.shields.io/badge/LinkedIn-0a0a0a?style=for-the-badge&logo=linkedin&logoColor=FF3B3B" alt="LinkedIn"/></a>
  <a href="https://github.com/subham-sahu06"><img src="https://img.shields.io/badge/GitHub-0a0a0a?style=for-the-badge&logo=github&logoColor=FF3B3B" alt="GitHub"/></a>
  <a href="https://codeforces.com/profile/subhamsahu06"><img src="https://img.shields.io/badge/Codeforces-0a0a0a?style=for-the-badge&logo=codeforces&logoColor=FF3B3B" alt="Codeforces"/></a>
  <a href="https://www.leetcode.com/subham_sahu01"><img src="https://img.shields.io/badge/LeetCode-0a0a0a?style=for-the-badge&logo=leetcode&logoColor=FF3B3B" alt="LeetCode"/></a>
  <a href="mailto:subhamsahu12927@gmail.com"><img src="https://img.shields.io/badge/Email-0a0a0a?style=for-the-badge&logo=gmail&logoColor=FF3B3B" alt="Email"/></a>
</p>

<p align="center"><img src="assets/terminal/footer.svg" alt="git push origin main" width="100%"/></p>
