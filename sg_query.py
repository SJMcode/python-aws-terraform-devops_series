# sg_query.py (BROKEN)
'''
Tasks:

Identify all syntax and structural violations in the create_sg_rule_filter parameter definition.
Explain why Python's compiler rejects the original function signature.
Refactor the function signature and the test call so that:
cidr_block is a required positional argument (first).
protocol is an optional positional/keyword argument with default 'tcp'.
*ports collects port integers.
description (default 'Default rule') and dry_run (default False) are keyword-only arguments.
**options captures any remaining keyword metadata.
Run the fixed script and provide the working code and terminal output.


'''
def create_sg_rule_filter(
    cidr_block: str,
    protocol: str = 'tcp',
    *ports: int,
    dry_run: bool,
    description: str = 'Default rule',
    **options: str,
) -> dict:
    return {
        'cidr_block': cidr_block,
        'protocol': protocol,
        'ports': list(ports),
        'description': description,
        'dry_run': dry_run,
        'options': options
    }

if __name__ == '__main__':
    # Test call: protocol='udp', cidr='10.0.0.0/16', ports 80 and 443, dry_run=False, owner='netops'
    result = create_sg_rule_filter('10.0.0.0/16', 'udp',80, 443,  dry_run=False, owner='netops')
    print(result)