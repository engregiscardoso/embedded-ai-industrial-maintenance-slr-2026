"""Runs triagem_llm.py (title and abstract screening) with Grok on Amazon Bedrock (us.xai.grok-4.6).

Same prompt, input and output as triagem_llm.py; only the Grok entry of MODELS is swapped from the direct
xAI API to Bedrock, with the same AWS keys as Claude and GPT. Called by rodar_triagem_llm.py for
--model grok; triagem_llm.py itself is not changed. The Bedrock call is the one used for Grok in the
full-text step (3_triagem_texto_completo): bedrock-runtime does not accept response_format, so it is not
sent; the prompt already asks for JSON.
"""
import sys

import triagem_llm as tl

GROK_BEDROCK = {"provider": "bedrock-xai", "model": "us.xai.grok-4.6"}
tl.MODELS = [GROK_BEDROCK if c["provider"] == "xai" else c for c in tl.MODELS]

_TL_CLIENT, _TL_CALL = tl.client, tl.call


def client(provider, model=""):
    return _TL_CLIENT("bedrock-openai" if provider == "bedrock-xai" else provider, model)


def call(cli, provider, model, user_text, effort=None):
    if provider != "bedrock-xai":
        return _TL_CALL(cli, provider, model, user_text, effort)
    import openai
    args = dict(model=model, messages=[{"role": "system", "content": tl.SYSTEM_PROMPT},
                                       {"role": "user", "content": user_text}])
    if effort:
        args["extra_body"] = {"reasoning_effort": effort}
    try:
        r, temp = cli.chat.completions.create(**args, temperature=0), 0
    except openai.BadRequestError as e:
        if not tl.refused_temperature(e):
            raise
        r, temp = cli.chat.completions.create(**args), tl.NO_TEMPERATURE
    u = getattr(r, "usage", None)
    tl.LAST_USAGE.clear()
    tl.LAST_USAGE.update(input_tokens=getattr(u, "prompt_tokens", None),
                         output_tokens=getattr(u, "completion_tokens", None))
    return r.choices[0].message.content, temp


tl.client, tl.call = client, call   # tl.main() and tl.call_with_retry() look these up at call time

if __name__ == "__main__":
    sys.argv[0] = tl.__file__
    sys.exit(tl.main())
