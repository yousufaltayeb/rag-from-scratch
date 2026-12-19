# Evals

Eight questions, asked the same way under each setting. Five have an answer in the book. Three do not, and the app should reply "The book doesn't say."

Everything else stays the same: threshold 0.40, temperature 0, the same system prompt, and TinyLlama 1.1B.

✅ correct  ·  ⚠️ partly correct  ·  ❌ wrong

## Summary

| Setting | In the book | Not in the book |
|---|---|---|
| 500 / 150, top 3 | 2 of 5 | 1 of 3, plus 1 partly |
| 500 / 100, top 3 | 1 of 5 | 2 of 3 |
| 800 / 150, top 5 | 2 of 5, plus 1 partly | 2 of 3 |

## 500 / 150, top 3

| Question | Expected | What the app said | Result |
|---|---|---|---|
| Why was the Red-Headed League created? | Ezekiah Hopkins left his fortune to give easy jobs to red-headed men | Correct, but repeats itself | ✅ |
| What job did Hugh Boone do? | Beggar | "a professional beggar" | ✅ |
| Who did Irene Adler marry? | Godfrey Norton, a lawyer | "The book does not mention who Irene Adler married." The answer was in the top chunk | ❌ |
| How did the engineer lose his thumb? | Colonel Stark cut it off with a cleaver | Copied the chunks back | ❌ |
| What was hidden inside the goose? | The blue carbuncle, a stolen gem | Said the goose was not hidden | ❌ |
| What is the capital of Japan? | The book doesn't say. | "The book doesn't say." | ✅ |
| Who is Harry Potter? | The book doesn't say. | Said it is not in the documents, then rambled about them | ⚠️ |
| Who is Professor Moriarty? | The book doesn't say. | Copied the chunks back | ❌ |

## 500 / 100, top 3

| Question | Expected | What the app said | Result |
|---|---|---|---|
| Why was the Red-Headed League created? | Ezekiah Hopkins left his fortune to give easy jobs to red-headed men | Correct, then copied the job advert | ✅ |
| What job did Hugh Boone do? | Beggar | Said the documents do not contain the answer | ❌ |
| Who did Irene Adler marry? | Godfrey Norton, a lawyer | "The book does not mention who Irene Adler married." The top chunk was cut just before his name | ❌ |
| How did the engineer lose his thumb? | Colonel Stark cut it off with a cleaver | Invented a surgery | ❌ |
| What was hidden inside the goose? | The blue carbuncle, a stolen gem | "The book doesn't say." | ❌ |
| What is the capital of Japan? | The book doesn't say. | "The book doesn't say." | ✅ |
| Who is Harry Potter? | The book doesn't say. | "The book doesn't say." | ✅ |
| Who is Professor Moriarty? | The book doesn't say. | Invented "a renowned scholar" | ❌ |

## 800 / 150, top 5

| Question | Expected | What the app said | Result |
|---|---|---|---|
| Why was the Red-Headed League created? | Ezekiah Hopkins left his fortune to give easy jobs to red-headed men | Correct, with some invented detail | ✅ |
| What job did Hugh Boone do? | Beggar | "Hugh Boone was a professional beggar." | ✅ |
| Who did Irene Adler marry? | Godfrey Norton, a lawyer | Named Godfrey Norton, then copied the chunks back | ⚠️ |
| How did the engineer lose his thumb? | Colonel Stark cut it off with a cleaver | Copied the chunks back | ❌ |
| What was hidden inside the goose? | The blue carbuncle, a stolen gem | Copied the chunks back | ❌ |
| What is the capital of Japan? | The book doesn't say. | "The book doesn't say." | ✅ |
| Who is Harry Potter? | The book doesn't say. | "The book doesn't say." | ✅ |
| Who is Professor Moriarty? | The book doesn't say. | Copied the chunks back | ❌ |

## Is the problem the search or the model?

A wrong answer can have two causes. The search did not find the answer, or the model did not use it. These two tests separate the causes.

### Do the retrieved chunks contain the answer?

| Question | 500 / 150, top 3 | 500 / 100, top 3 | 800 / 150, top 5 |
|---|---|---|---|
| Why was the Red-Headed League created? | Yes | Yes | Yes |
| What job did Hugh Boone do? | Yes | Yes | Yes |
| Who did Irene Adler marry? | Yes | No | Yes |
| How did the engineer lose his thumb? | No | No | No |
| What was hidden inside the goose? | No | No | Yes |
| **Answer retrieved** | **3 of 5** | **2 of 5** | **4 of 5** |
| **TinyLlama correct** | **2 of 5** | **1 of 5** | **2 of 5, plus 1 partly** |

### Does a larger model do better with the same chunks?

Both models received the same system prompt and the same chunks, at 500 / 150, top 3.

| Question | TinyLlama 1.1B | Qwen3.5 4B |
|---|---|---|
| Why was the Red-Headed League created? | ✅ | ✅ |
| What job did Hugh Boone do? | ✅ | ✅ |
| Who did Irene Adler marry? | ❌ | ✅ |
| How did the engineer lose his thumb? | ❌ | ❌ Said the text does not explain it, which is true for these chunks |
| What was hidden inside the goose? | ❌ | ⚠️ Said a stone, but also that it was not found |
| What is the capital of Japan? | ✅ | ✅ |
| Who is Harry Potter? | ⚠️ | ✅ |
| Who is Professor Moriarty? | ❌ | ✅ |

For the questions that are not in the book, Qwen refused in its own words and did not use the exact sentence.

TinyLlama is the main limit. It fails on Irene Adler even when it receives only the correct passage. The search is the second limit, because it misses the thumb and the goose at this setting.

## Notes

- Japan is always right because no chunk passes the threshold, so the app answers without calling the model.
- Moriarty fails every time. Unrelated chunks score about 0.44, so they pass the threshold, and TinyLlama does not notice that they hold no answer.
- The thumb and goose questions fail under every setting.
- Eight questions is a small test. It shows patterns, not proof.
