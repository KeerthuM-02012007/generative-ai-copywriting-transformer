import argparse
from prompt_templates import create_prompt
from generator import generate_content

parser = argparse.ArgumentParser(
    description="AI Copywriting and Tone Transformer"
)

parser.add_argument("--product", required=True)
parser.add_argument("--description", required=True)

parser.add_argument(
    "--platform",
    choices=["LinkedIn", "Instagram", "Email"],
    default="Instagram"
)

parser.add_argument(
    "--tone",
    default="Professional"
)

args = parser.parse_args()

prompt = create_prompt(
    args.product,
    args.description,
    args.platform,
    args.tone
)

result = generate_content(prompt)

print("\nGenerated Marketing Content:\n")
print(result)
