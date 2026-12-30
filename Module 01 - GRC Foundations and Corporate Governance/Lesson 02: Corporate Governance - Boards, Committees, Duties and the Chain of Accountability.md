# Lesson 02: Corporate Governance — Boards, Committees, Duties and the Chain of Accountability

## The Core Idea
In GRC, almost everything you need—budget, risk acceptance, delayed launches, rejecting a risky vendor—requires a decision from someone who doesn't report to you. Understanding corporate governance (boards, committees, charters, delegations, and minutes) isn't about loving paperwork; it's about knowing **where decisions legally sit** and **building a record so the organisation owns the decision, not an exposed individual**.

---

## 1. The Four Principles of Governance
These aren't corporate slogans—each one creates a testable rule for your security programme and fails in a predictable way:

* **Transparency (Upward honesty):** People overseeing the company must get complete, accurate info in time to make a judgment—including what is *not* working.
  * *Common failure:* **Filtered escalation.** Every layer softens bad news until a critical vulnerability becomes *"we are continuing to strengthen controls."*
* **Accountability (One name, not a team):** Specific individuals answer for specific outcomes. You can delegate the work, not the accountability—and if two people share it, nobody owns it.
  * *Common failure:* **Diffusion.** Putting "Platform Team" or "Shared: Dev & Security" as a risk owner.
* **Responsibility (Bounded authority):** Acting within a clearly defined scope and authority limit.
  * *Common failure:* Decisions made by people without authority, or everything stalling because nobody knows if they're allowed to act.
* **Fairness (Protecting those without a vote):** Considering all legitimate stakeholders, not just dominant shareholders. In GRC/privacy, this means protecting customers whose data you hold even though they don't sit on your risk committee (e.g., running a DPIA to assess harm to *people*, not just cost to the company).

---

## 2. The Board, Committees & Independent Directors
* **The board directs; management manages.** A board sets strategy, approves risk appetite, and *satisfies itself* that risk and control systems work. It relies on evidence, not just management's reassurances.
* **Independent directors** are outsiders with no day-to-day management role. When reading your report, they care about three things: *Is this managed competently? Am I getting the whole picture? Can I defend accepting this if it goes wrong?*
* **Two separate channels to the board:** Risk exposure usually goes to the **Risk Committee** (management's view), while independent testing goes to the **Audit Committee** (internal audit's view). Keep these separate so the board can spot overly optimistic reporting.

### Key Committees
* **Audit Committee:** Financial integrity, internal controls, audits, whistleblowing *(where your escalation path should end)*.
* **Risk Committee:** Risk appetite, top risks, emerging threats, and high-risk acceptances.
* **Remuneration Committee:** Executive pay/bonuses *(vital because pay drives behaviour more than policy)*.
* **Nomination Committee:** Board skills and succession (including tech/cyber literacy).
* **Tech / Cyber Committee:** Deep dives on tech strategy, architecture, and incident lessons *(in larger/tech-heavy firms)*.

---

## 3. Directors' Duties & Personal Exposure
Directors legally owe duties of care, skill, and diligence (and a former CISO on a board is held to a higher cyber standard than a non-technical director). Recent laws have made this personal:
* **EU NIS2:** Management bodies must approve cyber measures, get trained, and can be held **personally liable** for failures.
* **Brazil BCB Res. 6/2023:** Requires the board to approve the payment institution's cyber policy.
* **Regulatory Enforcement (e.g., SEC vs. SolarWinds):** Proved that what security leaders write down and tell the board matters legally.

**Informed oversight requires 4 things in your reporting:**
1. The actual position (including what's broken).
2. The basis for your numbers (where data comes from).
3. The specific decision requested (with options and consequences).
4. A record in the minutes (who decided, when, and why).

---

## 4. Delegation of Authority (DoA)
A Delegation of Authority matrix defines who can approve what, so trivial items don't clog the board and serious risks don't get buried.
* **Core design rule:** As residual risk goes **up**, approval authority goes **higher** and max acceptance duration gets **shorter** (e.g., Low risk = Risk Owner for 12 months; Critical risk = Risk Committee + Board notice for 3 months).
* **Push incident declaration low:** Let any SOC analyst declare a SEV-1 incident—a false alarm is far cheaper than a delayed response.

**The two ways delegation fails:**
1. **Upward failure:** Too conservative—minor stuff escalates, burying the real issues at item #9 with 4 minutes left on the agenda.
2. **Downward failure:** People approve things above their pay grade (e.g., a CTO quietly accepting a critical risk meant for the Risk Committee). *Always test your matrix by sampling real approvals each quarter.*

---

## 5. Committee Mechanics & Writing for a Board
* **Charters & Standing Agendas:** A committee charter defines its rules, quorum, and decision rights. A good standing agenda is boring and repeatable (starting with overdue actions from last time, then deltas, treatments, expiring acceptances, and decisions required).
* **Minutes that work:** Not a transcript. Record the matter, info considered, decision, decision-maker, rationale, actions (owner + date), and **any dissent** (which protects objecting members later).
* **Writing for busy directors:** A non-executive director spends ~4–15 minutes on your section inside a 200-page pack:
  * **Lead with the conclusion** and put the ask on page 1 (2 pages max; put details in an appendix).
  * **Report the delta, not the state:** Don't say *"we have 6 critical risks."* Say *"critical risks rose from 4 to 6 because..."*
  * **Never present a problem without a decision:** Ask for a clear choice (or state explicitly that no decision is needed).
  * **Never write "We are compliant" unqualified:** Always specify *with what, assessed by whom, as of when, and with what exceptions*.

---
