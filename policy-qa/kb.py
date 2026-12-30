# Ask the Bedrock Knowledge Base: AWS searches our policies and writes the answer.
import boto3

import settings

client = boto3.client("bedrock-agent-runtime", region_name=settings.AWS_REGION)
model_arn = f"arn:aws:bedrock:{settings.AWS_REGION}::foundation-model/{settings.MODEL_ID}"

question = "My lamp arrived broken. What can I do?"
response = client.retrieve_and_generate(
    input={"text": question},
    retrieveAndGenerateConfiguration={
        "type": "KNOWLEDGE_BASE",
        "knowledgeBaseConfiguration": {
            "knowledgeBaseId": settings.KB_ID,
            "modelArn": model_arn,
        },
    },
)
print(response["output"]["text"])
print("Sources:")
for citation in response["citations"]:
    for reference in citation["retrievedReferences"]:
        print("  " + reference["location"]["s3Location"]["uri"])
