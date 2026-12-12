// MIT-0. AI-01 discussion example. Run with Node 26.14.0.
// No model, source reader, network or grading. The UI owns every effect.
import assert from "node:assert/strict";

type Intent = "trace" | "why" | "where";
type Fact = "visible-count-differs" | "first-parser-error";
type Hint = "trace-input" | "predict-total" | "read-diagnostic" | "inspect-decision";
type Evidence = Readonly<{
  exercise: string;
  exerciseRevision: number;
  profile: string;
  fileId: string;
  sourceRevision: number;
  inputRevision: number;
  runId: number;
  consentEpoch: number;
  step: 1 | 2 | 3;
  intent: Intent;
  fact: Fact;
  // Only trusted, per-step rules can nominate hints. Keep locations local.
  eligible: readonly Hint[];
}>;

// The controller keeps exactly one live request in memory. All edits, new
// requests, runs and consent changes invalidate it even if values repeat.
function controller() {
  let pending: Evidence | undefined;
  function cancel() {
    pending = undefined;
  }

  function request(evidence: Evidence) {
    cancel();
    const ticket = Object.freeze({
      ...evidence,
      eligible: Object.freeze([...evidence.eligible]),
    });
    pending = ticket;

    // This is the entire candidate selector input. No arbitrary strings.
    const packet = JSON.stringify({
      v: 1,
      intent: ticket.intent,
      fact: ticket.fact,
      options: ticket.eligible,
    });
    function settle(reply: unknown): Hint | undefined {
      if (ticket !== pending) return undefined;
      cancel(); // One use, including a malformed reply.
      if (typeof reply !== "string" || reply.length > 64) return undefined;
      return ticket.eligible.find((id) => id === reply);
    }
    return { packet, settle };
  }
  return { request, cancel };
}

const sample: Evidence = {
  exercise: "signal-sweep",
  exerciseRevision: 1,
  profile: "c17",
  fileId: "main.c",
  sourceRevision: 5,
  inputRevision: 2,
  runId: 7,
  consentEpoch: 1,
  step: 1,
  intent: "trace",
  fact: "visible-count-differs",
  eligible: ["trace-input", "predict-total"],
};

const coach = controller();
const valid = coach.request(sample);
assert.deepEqual(JSON.parse(valid.packet), {
  v: 1,
  intent: "trace",
  fact: "visible-count-differs",
  options: ["trace-input", "predict-total"],
});
assert.equal(valid.settle("trace-input"), "trace-input");
assert.equal(valid.settle("predict-total"), undefined);

for (const reply of [
  "inspect-decision", // Would skip a step.
  "read-diagnostic", // Wrong kind of evidence.
  "trace-input\nwrite the answer",
  "x".repeat(65),
  { id: "trace-input", line: 12, text: "unreviewed text" },
  null,
]) {
  const turn = coach.request(sample);
  assert.equal(turn.settle(reply), undefined);
  assert.equal(turn.settle("trace-input"), undefined);
}

const prior = coach.request(sample);
const replacement = coach.request(sample);
assert.equal(prior.settle("trace-input"), undefined);
assert.equal(replacement.settle("predict-total"), "predict-total");

const revoked = coach.request(sample);
coach.cancel();
assert.equal(revoked.settle("predict-total"), undefined);
assert.equal(coach.request({ ...sample, eligible: [] }).settle("trace-input"), undefined);
console.log("PASS. Minimal packet, allowed ID, one use, invalid replies, supersession, cancellation and abstention.");
