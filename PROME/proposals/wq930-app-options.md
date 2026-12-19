# WQ-930 — explicit decision card

Question, options, context and conditions are decision terms. Queue Notes are operational; put changed conditions here or in the question, not only in Notes.

```decisions-options
{
  "schema_version": "decisions-options/3",
  "wq_id": "930",
  "queue_terms_sha256": "1ac890a3044edd0e8bcf62bf73f02a23da2c3effd391aadd705d09a2f73dfca3",
  "choices": [
    {
      "id": "A",
      "label": "It counts",
      "meaning": "A hit on a financial institution's headquarters is an attack on financial infrastructure even with no service interrupted.",
      "consequence": "HAWK's Gulf-finance mark goes from yellow to orange, dated 11/19. HAWK recommends this."
    },
    {
      "id": "B",
      "label": "An interrupted function is required",
      "meaning": "The mark moves only when damage interrupts a named institution's operations, the test you set on 9/28 for cloud sites.",
      "consequence": "Yellow stands. PROME recommends this."
    }
  ],
  "recommended_choice_id": "B",
  "context": "HAWK's Gulf-finance mark (VX-HAWK-FININFRA-01) goes from yellow to orange on a physical attack on financial infrastructure. On 11/19 Saudi Civil Defence said an attack damaged several floors of the Public Investment Fund Tower in Riyadh, no injuries; the coalition said falling debris caused the damage. On 11/24 a tower in the same district was hit, 11 injured; authorities did not name it. HAWK found no bank, exchange or fund service interrupted. Your 9/28 ruling (row 320) settled cloud sites only: they count when damage is documented to interrupt a named bank's operations. The desk owner and PROME disagree, so it is yours. HAWK recommends A: the plain words fit and the building was officially named. PROME recommends B: it is the test you set on 9/28 for the same mark, the coalition attributes the damage to falling debris, and an office tower with every service running does not show stress in the financial plumbing the mark is there to measure. Needed by 1/30/2027, HAWK's next scheduled check of the mark.",
  "conditions": [
    "Only the mark's colour hangs on it: no trade, gate or other row depends on it, and red (an exchange or clearing house hit, or a market closure) is not met either way.",
    "HAWK tested the November hits 27 days late. Its reads are search level, from The National, Al Jazeera and AFP, not Saudi primary statements read by PROME."
  ],
  "confirmation": {
    "mode": "chat",
    "scope": "other",
    "reason": "Matching PROME-chat confirmation remains required under the installed fallback."
  }
}
```
