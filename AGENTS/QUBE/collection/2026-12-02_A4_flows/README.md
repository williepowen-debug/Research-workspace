# A4 — QQQ fund flows and net assets, from the fund's SEC filings (2026-12-02)

> ⚠️ **2026-12-02 correction pointer:** the July 2026 creations figure (+$99.5B) and the 2026 total (+$110.6B) below do NOT reconcile with the fund's own net assets; UNVERIFIED, do not cite. See `../2026-12-02_A4-check_july-2026-flow/README.md`. The rest of this folder stands as filed.

**Built:** 2026-12-02 21:27 ET by QUBE. **Rebuild:** `.venv/bin/python -I AGENTS/QUBE/collection/2026-12-02_A4_flows/scripts/build.py` (re-uses saved N-PORT XMLs; fetches new ones).
**Source:** all 29 N-PORT-P filings of Invesco QQQ Trust, Series 1 (CIK 1067839), Part B monthly flows (USD sold, reinvested, redeemed) and quarter-end net assets; declared SEC contact. **Observation:** months 2019-07 to 2026-09 (87); the October–November 2026 selloff months are NOT yet published (the 12/31 quarter files about end of February 2027). One source (the fund's own filing), REPRODUCED.
**Not held:** the fund's own daily shares outstanding (Invesco refused automated requests, HTTP 406). Yahoo's one-point sharesOutstanding 393.1M is printed in `summary.txt` for reference only. QQQM sits in another trust and was not pulled.
**Read:** net creations 2026 to September +$110.6B in 9 months, against +$23.9B for all of 2025; July 2026 alone +$99.5B ($187.0B created, $87.5B redeemed). September 2026 −$3.9B. Net assets $499B at 9/30.

## Manifest (sha256 at commit)

| File | Bytes | sha256 |
|---|---|---|
| `monthly_flows_nport.csv` | 8,093 | d0e2722ca6b135362e8cd9420e48bc56a095f032149628e2a047205ee2065722 |
| `net_assets_nport.csv` | 1,127 | 214ed5557bbb44784320d89924995344a7eddd3bcff54432ae849d3dd1f2f02c |
| `scripts/build.py` | 4,007 | 4bfaf958c34e0d6e87f56a60eb9dad4138dcb3af67fb02ef62619103c369470d |
| `sources/nport_0001067839-25-000007.xml` | 109,309 | 7d846c56eeb524385ee40117aaed4b1de681df7eab25a88af2b2f586bd889cb4 |
| `sources/nport_0001067839-26-000016.xml` | 109,556 | 9ea743d80b511852c238f9b4281a35f7db5f61d19f2fbd8a43cc0b921d0a3079 |
| `sources/nport_0001067839-26-000024.xml` | 111,284 | 9ecd92e1b08e558378ecd01f05b82d36d6caf6031138a2a01c040dbc9f5fbbbd |
| `sources/nport_0001067839-26-000030.xml` | 116,905 | 86f2d61f048c29209592872c5807e6e220d02e0dd7ea9164af446f36561c8d22 |
| `sources/nport_0001067839-26-000035.xml` | 116,286 | daae43a463f7108ff57ef0e3ade0b356a13d84069d792df784b2decf076de318 |
| `sources/nport_0001752724-19-184787.xml` | 110,862 | f2930e9ef458c8157043c73feb22553bce7769c843ad49c0128f4a3e4ce01c38 |
| `sources/nport_0001752724-20-043463.xml` | 110,671 | b0ebbf70bd3a50640f5900e4df33e5c5c2d8b9f0e985c09f1360addd27ef2582 |
| `sources/nport_0001752724-20-112621.xml` | 110,777 | 2f6d9fc17c2b1bb64bebe4fcc54179d9ab907cf91ef85399422cfa962f6736b3 |
| `sources/nport_0001752724-20-174500.xml` | 110,793 | b7e953f57a83f0f7e404fa420a211cb851b01086919cb929bbed8f1be7e8bebe |
| `sources/nport_0001752724-20-251748.xml` | 110,777 | 2012806ae608b24290718289c124a75a45e0d56dc7b00d7079482fd4b2256fcb |
| `sources/nport_0001752724-21-043706.xml` | 109,916 | d9fbfb336f82732182f553761155e3db550fd042c96047105120f072d84bab76 |
| `sources/nport_0001752724-21-113764.xml` | 109,890 | f6905935cfee0bf673e722e72ff2ebbc7bc10aa1972af96e31076530d241f040 |
| `sources/nport_0001752724-21-190995.xml` | 109,900 | 139239f92e4e73300b1ba6a9cdb060069f5e7694c1a522ff02a1ffaff8be7be0 |
| `sources/nport_0001752724-21-250330.xml` | 109,872 | 2c72158be5d0f86694081caebcdec01e9b88c27baabea1763302abc940c1d369 |
| `sources/nport_0001752724-22-046874.xml` | 109,016 | 299f461b2acbeb9a1316ac6d0723393693bcc921cd41b59baa4da7a376f883f7 |
| `sources/nport_0001752724-22-116978.xml` | 109,921 | 4aec4ee7c1478bb47a00b3849d8d3e0859c8d98c704998100eebc803589f4e28 |
| `sources/nport_0001752724-22-184608.xml` | 109,950 | e0e0376fed19d6c202829361417ee63e337dda1d4222cab9162f8295fc6c721f |
| `sources/nport_0001752724-22-266948.xml` | 109,862 | d775e62be5a4d5bdf4dd6cc839803ca3a141aa6ed17430d2e11c56aba2e88695 |
| `sources/nport_0001752724-23-047901.xml` | 109,095 | 9ae7e606c7fab7c8c0d2e29dd1e58600e24af6014717e057d2073b95f4fa8e42 |
| `sources/nport_0001752724-23-124038.xml` | 109,075 | b9938145f674cdb8eb5f000887d92bd12dc49d2bd1a6b64dc607d574c64f8d79 |
| `sources/nport_0001752724-23-198395.xml` | 109,147 | 0b5d77c8905cdfadd14d5ed93259f8d27b5a68f91f829eac53d8965412d677d4 |
| `sources/nport_0001752724-23-269960.xml` | 109,147 | 5a9d80e6fcd288e79822440b3a0136c49216d767c3a2ae8b3598f8772edfb613 |
| `sources/nport_0001752724-24-049569.xml` | 109,254 | 66e3338928cb8330f5ec3308362cb299569fcc37760325d0d238a4a2ee6bc33e |
| `sources/nport_0001752724-24-126831.xml` | 109,228 | 11f7492acb522eda421e8c12ec6baffaf5eed01d4ab640e2d4cb8a322da46c9f |
| `sources/nport_0001752724-24-196011.xml` | 110,126 | 41cbd07fd6cd07d14574ec5fbf9f69c1f3b9b55dcacba3a72c41fc2b7ba4cbaf |
| `sources/nport_0001752724-24-274837.xml` | 109,217 | 00225eb4cfeed299c30125059841990ec45070247f9b74223edbb2c04b5d8ccb |
| `sources/nport_0001752724-25-039757.xml` | 109,297 | 88427faa505f2cffc29c0dee555c5e4cc4b1fc7fdfab4cfefea99f75e0fcfcf1 |
| `sources/nport_0001752724-25-127952.xml` | 109,267 | 5d6dbc3a355290262aac0b4969f915021548f388736c7860f0435003ab54badd |
| `sources/nport_0001752724-25-211318.xml` | 109,323 | fc0f967d11f34bdde899c97c04dce8b85e5d68f2db0879ccf1fcb9b23a7ca015 |
| `sources/sec_submissions_CIK0001067839.json` | 49,537 | 12fd6d72336fa91d9184ba4fe636d356aadb519f7f25d12715d75e8751dd153b |
| `summary.txt` | 1,448 | 8faaac567028ef66c75e5231cb020ab3456dffbc0296f3f471af4a9bc4eb9880 |
