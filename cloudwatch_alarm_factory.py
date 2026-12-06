import pprint
from typing import Any


def build_alarm_payload(
    alarm_name: str,
    metric_name: str,
    namespace: str = "AWS/EC2",
    *,
    threshold: float = 80.0,
    comparison_operator: str = "GreaterThanOrEqualToThreshold",
    evaluation_periods: int = 2,
    alarm_actions: tuple[str, ...] | list[str] = (),
    **dimensions: str,
) -> dict[str, object]:
    """Build a boto3-compatible CloudWatch put_metric_alarm configuration payload."""
    if not isinstance(threshold, (int, float)) or isinstance(threshold, bool) or threshold < 0:
        raise ValueError(f"threshold must be a non-negative number, got {threshold!r}")

    formatted_dimensions: list[dict[str, str]] = [
        {"Name": k, "Value": v} for k, v in dimensions.items()
    ]

    payload: dict[str, Any] = {
        "AlarmName": alarm_name,
        "MetricName": metric_name,
        "Namespace": namespace,
        "Threshold": float(threshold),
        "ComparisonOperator": comparison_operator,
        "EvaluationPeriods": evaluation_periods,
        "AlarmActions": list(alarm_actions),
        "Dimensions": formatted_dimensions,
    }
    return payload


def main() -> None:
    # Call 1: EC2 High CPU Alarm using defaults and multiple dimensions
    ec2_alarm = build_alarm_payload(
        "EC2-High-CPU-Utilization",
        "CPUUtilization",
        InstanceId="i-0123456789abcdef0",
        AutoScalingGroupName="asg-prod-app",
    )

    # Call 2: Custom Lambda Error Alarm with keyword-only configurations
    lambda_alarm = build_alarm_payload(
        "Lambda-Payment-Processor-Errors",
        "Errors",
        namespace="AWS/Lambda",
        threshold=5.0,
        evaluation_periods=1,
        alarm_actions=["arn:aws:sns:us-east-1:123456789012:OpsAlerts"],
        FunctionName="payment-processor",
    )

    print("=== Call 1: EC2 High CPU Alarm ===")
    pprint.pprint(ec2_alarm, sort_dicts=False)

    print("\n=== Call 2: Custom Lambda Error Alarm ===")
    pprint.pprint(lambda_alarm, sort_dicts=False)


if __name__ == "__main__":
    main()