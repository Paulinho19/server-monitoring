import boto3

ecr_client = boto3.client("ecr")

repository_name = "server-monitoring"
response = ecr_client.create_repository(repositoryName=repository_name)

repository_uri = response["repository"]["repositoryUri"]

print(f"Repository URI: {repository_uri}")