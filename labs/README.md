# Run the teaching labs

From the repo root:

```sh
python3 examples/python/rule_audit.py --test
rustc --edition=2021 -D warnings --test examples/rust/rule_audit.rs -o /tmp/rbes-rule_audit-test
/tmp/rbes-rule_audit-test
rustc --edition=2021 -D warnings examples/rust/rule_audit.rs -o /tmp/rbes-rule_audit
/tmp/rbes-rule_audit
python3 examples/python/why_trace.py --test
rustc --edition=2021 -D warnings --test examples/rust/why_trace.rs -o /tmp/rbes-why_trace-test
/tmp/rbes-why_trace-test
rustc --edition=2021 -D warnings examples/rust/why_trace.rs -o /tmp/rbes-why_trace
/tmp/rbes-why_trace
```

The finite truth-table comparison establishes behavior on the enumerated cases. The trace tests a deterministic toy routing policy. Neither program reproduces the historical consultation system.
