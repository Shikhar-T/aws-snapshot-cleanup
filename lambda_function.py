import boto3

ec2 = boto3.client('ec2')

def lambda_handler(event, context):

    snapshots = ec2.describe_snapshots(OwnerIds=['self'])['Snapshots']

    for snapshot in snapshots:

        snapshot_id = snapshot['SnapshotId']
        volume_id = snapshot.get('VolumeId')

        print(f"Checking Snapshot: {snapshot_id}")

        try:
            # Check if volume exists
            volume_response = ec2.describe_volumes(
                VolumeIds=[volume_id]
            )

            volume = volume_response['Volumes'][0]

            # Check if volume attached to EC2
            attachments = volume['Attachments']

            if len(attachments) == 0:

                print(f"Deleting stale snapshot: {snapshot_id}")

                ec2.delete_snapshot(
                    SnapshotId=snapshot_id
                )

        except Exception as e:

            # Volume does not exist
            print(f"Volume not found for snapshot {snapshot_id}")

            print(f"Deleting snapshot: {snapshot_id}")

            ec2.delete_snapshot(
                SnapshotId=snapshot_id
            )

    return {
        'statusCode': 200,
        'body': 'Snapshot cleanup completed'
    }
