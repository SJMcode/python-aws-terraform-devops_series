def assess_node(node_data, config_patch):
    node_data.setdefault('region','us-east-1')
    node_data.setdefault('restart_count', 0)

    config_patch.update({'last_audited': '2025-01-01'})

    if node_data.get('cpu_pct', 0) > 85 or node_data.get('mem_pct', 0) > 90:
        decision = 'SCALE_UP'
    elif node_data.get('cpu_pct', 0) < 15 or node_data.get('mem_pct', 0) < 20:
        decision = 'SCALE_DOWN'
    else:
        decision = 'HEALTHY'
    node_data.update({'decision':decision})

    return node_data

node_A = {'node_id': 'vm-101', 'cpu_pct': 92, 'mem_pct': 75} 
node_a_patch = {'cluster': 'prod-alpha', 'tags': ['frontend']}

node_B = {'node_id': 'vm-102', 'cpu_pct': 10, 'mem_pct': 15, 'region': 'eu-west-1'} 
node_b_patch =  {'cluster': 'staging'}

node_a_assess = (assess_node(node_A, node_a_patch))
print(node_a_assess)
node_b_assess = (assess_node(node_B, node_b_patch))
print(node_b_assess)