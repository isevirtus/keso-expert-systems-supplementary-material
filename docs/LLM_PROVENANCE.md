# Staffing-LLM provenance

The staffing-LLM condition was executed on August 27, 2026 in three separate
temporary chats through the ChatGPT web interface. The interface displayed the
model label `GPT-5.6 Sol` and `High` reasoning mode. This label is interface
metadata, not an immutable API model identifier.

Each execution used the same zero-shot prompt and graph-aligned pseudonymized
inputs: developer profiles, collaboration evidence, neutral project
requirements, and required team sizes. The task requested feasible teams that
prioritized mandatory technologies, then optional technologies and prior
collaboration. GA and MILP outputs and the evaluator scoring formula were
withheld.

The predefined selection rule retained the first complete, structurally valid
response in full before evaluator scoring or practitioner judgment. Response 1
was retained, response 2 contained invalid JSON and was discarded in full, and
response 3 was valid but unused. The same 16 teams from response 1 were used in
the practitioner revalidation and the separate industrial computational
comparison; the LLM was not rerun for the human condition.

An earlier condition was excluded because the supplied history could expose or
reconstruct membership in target-project historical teams. For the replacement
condition, 91 direct links to the 16 target projects were removed from 78
profiles. The collaboration graph remained available, so this control mitigates
specified direct leakage rather than removing all retrospective information.

The 16 retained teams were reused in the second review. The four historical matches that affected the design came from the discarded run. See [the comparison protocol](PRACTITIONER_REVALIDATION.md).

## Public records and repetition boundary

The companion repository archives the [prompt](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/prompt/prompt_exact.txt), [retained response](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/responses/response_1_raw.txt), [invalid response](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/responses/response_2_raw_invalid.txt), [unused response](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/responses/response_3_raw_unused.txt), and [selection record](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/traceability/response_selection_record.md). The [crosswalk](https://github.com/Felipeomc/expert-guided-stfp-seip-2027-supplementary-material/blob/54ba0a31d06156d5a64de6048b454a03c302c786/llm_experiment/traceability/practitioner_second_round_crosswalk.csv) identifies the 16 LLM cards.

The archive lets readers inspect what was selected. Temporary chat identifiers, hidden service settings and an immutable model build are unavailable. Repeating a prompt need not regenerate the same teams. The judgments concern one retained response.
