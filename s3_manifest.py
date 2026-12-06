def generate_bucket_manifest(bucket_name: str, region: str='us-east-1',*, versioning: bool = False,block_public_access: bool = True, **tags: str ) -> dict:

    return {
       'Bucket': bucket_name,
       'Region': region,
       'Configurations': {
           'Versioning': versioning,
           'BlockPublicAccess': block_public_access
       },
       'Tags': tags
   }

if __name__ == '__main__':
    manifest = generate_bucket_manifest('s3', versioning=True, block_public_access=False, bucket='s3', testing='Done', build='pass')
    print(manifest)
    