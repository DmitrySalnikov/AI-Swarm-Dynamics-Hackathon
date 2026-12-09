# Asynchronous dialogue entry and shared observation time

Status: implementation proposal, updated 30 October 2026. This document plans the work;
it does not authorize or start new generation or embedding requests.

## Objective and scope

Implement Andrey's proposal from the drawing and two voice messages supplied on
27 October: agents first work independently, enter communication as they finish,
and retain their latest observed embedding while they produce no new text.
Measure the transition without stretching each author's trajectory to a common
relative progress or fabricating output during waiting.

The dialogue and independent conditions belong to one experimental design.
Implement the dialogue protocol, event recording, asynchronous vector
reconstruction, and the corresponding independent-control path using shared
execution and measurement rules. Agree on task IDs, baseline orders, tokenizer,
output channels, model settings and artifact schema across conditions.
Researcher ownership of baseline generation is not assigned by this plan.

"Initial private work" means each agent generates its own solution to its
assigned initial task. It does not denote a separate dataset or generation
service supplied by Andrey. For example, agent 1 receives initial task A and
agent 2 receives initial task B in both conditions; each then produces its own
response. Matched assignments and prompts do not require identical generated
text. A timeline should label this stage "Initial private task" and label the
control "Independent condition", without researcher names.

The scientific question is whether geometry changes around the introduction of
communication beyond changes associated with tasks, text lengths and scheduling.
This pilot validates measurement and execution; it does not validate a detector.

## What the source proposal establishes

- Each agent receives an independent initial task. The comparison groups use
  matched initial tasks and assignments.
- Entry into chat is individual: the first finisher can send a message while
  other agents are still working on their initial tasks.
- In the independent condition, finishing the initial task triggers the ordinary
  subsequent task sequence without communication.
- A first embedding becomes available after a full text window; later embeddings
  update after a stride of new tokens. Between updates, keep the last vector.
  The voice example uses a 1,000-token window and a 500-token stride.
- The common horizontal axis remains undecided in the voice messages. Actual
  elapsed observation time below is a proposed implementation choice.

The exact dialogue policy, later task allocation and observation horizon also
need an explicit implementation contract. Defaults below are proposals, not
additional instructions attributed to Andrey.

## Existing implementation to reuse

- `swarm_pipeline/gradual_scheduler.py`: completion-driven scheduling, one
  outstanding call per agent and reservation backpressure.
- `swarm_pipeline/window_pilot.py`: immediate reporting after a solve, retained
  histories and immutable contexts for requests already in flight.
- `swarm_pipeline/audit_gradual.py`: replay of dispatch, application and delivery
  order, plus verification of own-output exports.
- `swarm_pipeline/stable_live.py`: streaming output and retained interrupted
  fragments. It currently stores aggregate stream diagnostics, not the complete
  timestamped text-delta journal needed for window-level observation times.
- Existing tokenizer, embedding cache and geometry functions. Reuse formulas
  and record their versions; do not change metrics to obtain a desired curve.

The current gradual protocol starts with distribution and only overlaps
post-solve reports with other solves. It does not implement independent
prehistory followed by individual entry into distribution.

Existing token-index and no-holding analyses remain valid under their own
contracts. Add a separately named analysis mode and protocol version; preserve
their source artifacts and historical results. Uncommitted trajectory scripts
already present in the checkout are outside this planning change.

## Proposed first protocol

Use ten agents and two disjoint task pools: ten initial tasks and ten subsequent
tasks. Preserve one initial assignment per agent across comparison conditions.
Choose from existing task material where possible; use shared task-quality and
length criteria across conditions. Existing baseline experiments are reference
material to review for reuse, not a separate required input from one researcher.

| Stage | Dialogue condition | Independent condition |
| --- | --- | --- |
| Initial work | Solve the assigned initial task privately | Same initial assignment and private prompt |
| Individual completion | Enable chat access and dispatch the first preference message | Start the next task in the recorded baseline order |
| Subsequent work | Negotiate ownership, solve an assigned subsequent task, report | Continue the independent task sequence |
| Finalization | Retain an explicit common-result barrier and individual final commits | Stop according to the recorded baseline protocol |

### Agent state and message rules

1. Track each agent independently through `prelude`, `distribution`, `solving`,
   `reporting`, `waiting` and `finished`. There is no global barrier between
   initial work and distribution, or between distribution and solving.
2. Do not reveal peer messages or subsequent task statements during the initial
   task. Preserve the agent's own completed history when it joins.
3. Finishing the initial task enables a separate preference-message request,
   followed by a separate claim request. Reuse the explicit one-action prompts;
   do not ask the agent to combine solving, sending and claiming in one action.
4. Persist published messages in a shared journal. On joining, an agent receives
   messages published before its request snapshot, including earlier messages
   from agents that joined first. It never receives future messages.
5. Validate claims atomically when applied. A rejected conflicting claim gets
   a recorded retry with current availability. Rejecting it never overwrites
   another agent's assignment or rewrites the original request.
6. Start the subsequent solve immediately after a successful claim. Keep the
   first version's solve private; messages arriving during it enter the inbox
   for the next request. Do not interrupt an in-flight provider call.
7. Publish the result after that agent's subsequent solve. Later report turns
   can read prior published messages. Keep one immutable final result packet
   after every required result is available, followed by individual commits.
8. Waiting agents make no periodic filler calls. Retain pending inbox messages;
   dispatch only the next turn permitted by the protocol. For this MVP, completed
   reporters wait for the final packet. Repeated free-form chat is a later,
   separately specified variant.

This first version is structured dialogue about assignment and results. It does
not establish peer-assisted reasoning during the long private solves. The final
common packet and answer format can themselves cause convergence and must be
identified in the analysis.

The initial private task prompt must be identical between conditions. Later
instructions arrive only at the transition. Use matched initial call settings
and record seeds; do not assume matching seeds guarantee identical outputs.

## Comparison contract and task confounds

Required first comparison: dialogue entry versus the independent condition,
both with the same initial assignments, generation settings, worker limit,
window rules and output channels. Keep private histories in both conditions;
any memoryless baseline is a separately labelled variant.

The ordinary baseline can solve a different number and sequence of subsequent
tasks. Record this explicitly: a difference from that baseline is not an isolated
communication effect. Never label cyclic offsets as guaranteed different current
tasks on elapsed time. Keep task identity and task transitions as diagnostic
annotations alongside geometry.

Before claiming an interaction effect, add a matched private control with one
subsequent task per agent, the same agent-task assignments realized in the swarm,
and no peer input. It controls task allocation during solving. Final convergence
still requires an additional format/shared-packet control for causal attribution.
This stricter comparison follows the operational pilot; it is not a full new
factorial study in the initial implementation scope.

## Shared time and vector reconstruction

### Primary clock: elapsed local observation time

Set the run origin before dispatching its first requests. Record UTC wall time
for provenance and monotonic elapsed time for within-run ordering. Document how
resumes create new process-clock segments without overlapping or reversing time.

Persist every received text delta, its channel and its reception time. These are
client observation times, not unobservable model-internal token production times.
Network buffering, queueing and provider concurrency affect this clock. Record
dispatch, first text, completion and coordinator application separately.

Do not interpolate token times across a completed call. Historical outputs with
only call start/end or first/last-chunk timestamps cannot recover the required
window timing. They may support a labelled call-completion approximation, never
an exact replay of the new measurement.

### Window rule

- Proposed MVP: W=1,000 tokens, stride=500, matching the voice example. Keep
  these configurable; existing widths are later sensitivity analyses.
- Build one continuous own-output stream per agent, without resetting the grid
  at phase boundaries. Use only full windows. Windows may cross a transition.
- Maintain `reasoning` and `visible output` channels separately in storage.
  For continuity with existing studies, report own reasoning plus visible output
  as the primary research view, and visible-only as a separately labelled view.
  Neither view embeds received messages, prompts or replayed history as new text.
- Preserve the observed ordering of text across channels in the combined view.
  Do not pretend an SSE chunk is a token or sum independently tokenized chunks.
  Use the frozen tokenizer and a stable-prefix/finalization rule, including
  explicit end-of-response handling. Save source offsets for every window.
- A window becomes available only after its required text and token boundaries
  have been observed and finalized. Record that availability time. Do not use
  future text or an embedding API completion timestamp as the observation time.
- Compute embeddings after generation when convenient; geometry uses recorded
  text availability times. Reuse exact-content cached embeddings.

For a shared observation time t, select each agent's most recent full window
available at or before t. If none exists, the agent is absent. Otherwise its
vector remains unchanged until the next full-window update, including during
waiting. Do not synthesize a zero vector or copy another agent's vector.

Publish the canonical trajectory at the union of all vector-update times, with
deterministic ordering for ties. A regular elapsed-time grid is a display-only
resampling of the same stepwise states. Also provide cumulative total observed
output tokens as a secondary event coordinate; do not call it elapsed time or
align agents by their individual token counts.

### Coverage, staleness and horizon

- Show represented-agent count N at every observation. Highlight the interval
  after every agent has produced a first full window; do not silently trim it.
  If this interval never exists, report that limitation without regenerating
  short outputs until the plot looks complete.
- Show how many agents updated at each point, vector age since its last update,
  and agent status. Distinguish waiting, completed and failed agents. Holding a
  vector keeps a representation available; it does not mean the agent is active.
- Use a geometry minimum of four represented agents, consistent with existing
  analysis. Report full-ten-agent summaries separately. Changing-N portions are
  coverage diagnostics. R and mean pairwise cosine are not independent evidence.
- Hold completed agents' last vectors until the recorded analysis horizon.
  End the primary descriptive curve at the last observed vector update within
  the predeclared run/time limit. Do not extend a stationary tail as evidence.
  Record protocol termination even if it produces no new full window.
- Retain all failures and partial text in provenance; identify interrupted runs.
  Overlapping windows and repeated held vectors are not independent replicates.

## Event journal and outputs

Version the event schema and record at least:

- Run, agent, call and event IDs; monotonic order and elapsed timestamp; UTC
  timestamp; process segment; event kind; phase/status before and after.
- Request dispatch, received text deltas with channel/offsets, response completion
  and application, private submissions, chat entry, publication, inbox snapshot
  delivery, successful/rejected claims, waits, final packet and terminal states.
- Message IDs and publisher; the exact inbox snapshot referenced by each request.
  Publication, inclusion in a request, and an observable response are different
  events; avoid asserting that an agent internally read or used a message.
- Window ID, source offsets/hash, channel, tokenizer version, W/stride,
  availability time, embedding identity and original task/call provenance.
- Configuration and source hashes, task/order/assignment hashes, provider usage,
  actual model identifiers and recovery events. Never serialize credentials.

Suggested new outputs under a separate ignored artifact root:
`manifest.json`, `events.jsonl`, `windows.jsonl`, `geometry.csv`, `audit.json`,
raw per-call journals and figures. The figure should pair an agent activity/chat
timeline with geometry, N and vector age on the same elapsed-time axis. Mark
first chat publication, each agent's entry, last initial completion and final
packet; these labels annotate events and do not shift or reset windows.

## Implementation sequence and acceptance gates

1. **Freeze the contract.** Review the proposed protocol and schema with the
   team. Resolve task pools, downstream chat scope and the
   elapsed-time default. Write exact English prompts and a small worked event
   trace. Treat proposed defaults as reviewable decisions.
2. **Implement and test observation replay offline.** Use scripted agents with
   unequal generation speeds and explicit idle gaps. Produce a small inspectable
   timeline and geometry reconstruction without a model or embedding request.
3. **Extend asynchronous execution.** Add the initial private stage, individual
   joins, atomic claims and message snapshots. Reuse the current budget-aware
   scheduler and auditing infrastructure instead of adding another independent
   scheduler. Keep historical protocol versions reproducible.
4. **Instrument streaming and export.** Add durable delta journals and deterministic
   replay. Verify stream-to-text reconstruction and tokenizer boundaries. A
   coordinator applies actions exactly once; a journaled response is recoverable
   without another provider request. An unknown request outcome halts or requires
   a separately recorded recovery decision, never an invisible replay.
5. **Run a small live operational probe after implementation review and a new
   explicit budget decision.** Start with three agents and deliberately unequal
   initial-task durations. Verify real overlap between the first chat activity
   and unfinished initial work, before any ten-agent scientific run.
6. **Run the first paired ten-agent pilot.** Use one agreed task level and the
   corresponding independent condition. Produce execution audits and descriptive plots; record
   actual costs and uncovered intervals. Expand to independent group repeats
   only after the pilot demonstrates the intended protocol and measurement.

Required offline checks: first-window eligibility; exact stride updates; unchanged
vector during idle intervals; different agents updating independently; no future
messages/text; chunk-boundary tokenization; windows crossing phases; simultaneous
events; late joins with prior chat; conflicting claims; immutable in-flight
contexts; one outstanding request per agent; identical initial instructions;
exactly-once recovery; missing/short/failed agents; cached embeddings requested
once per content identity; and preservation of the existing protocol tests.

A successful probe needs trace evidence of an early join while another initial
task is still running, a later request containing previously published chat,
and at least one genuinely idle interval with a held vector. If durations do not
produce overlap, report that outcome; do not claim asynchronous behavior from
the implementation's name alone. A synthetic offline trace proves scheduling
logic, not model interaction.

## Definition of done and limits

Deliver a documented protocol and prompts, timestamped event export, deterministic
asynchronous vector replay, passing targeted execution/measurement checks, and
an audited pilot report if a paid pilot is subsequently authorized. Every figure
must expose represented-agent count and held-vector staleness.

Do not add synthetic padding, introduce
mid-generation message injection, tune prompts for a visible separation, train
a detector, or launch a full rung/model grid as part of this first task. The new
protocol can still exhibit task-order waves; holding vectors is an observation
policy, not a demonstrated correction for those waves.

Planning alone incurs no API spend. Historical spending approvals are recorded
history, not a new cap for this experiment. Estimate costs from the implemented
call schedule before proposing a pilot budget. No commit, push, team message or
publication is included in this planning request.
