# Checks that Python can reach our AWS account: lists Amazon's AI models on Bedrock.
import boto3

import settings

bedrock = boto3.client("bedrock", region_name=settings.AWS_REGION)
response = bedrock.list_foundation_models(byProvider="amazon")
for model in response["modelSummaries"]:
    print(model["modelId"])
