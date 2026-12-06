data = [
    {"name": "Safir", "age": 30, "weight": 95},
    {"name": "Amina", "age": 26, "weight": 58},
    {"name": "Rohan", "age": 34, "weight": 82},
    {"name": "Meera", "age": 29, "weight": 63},
    {"name": "Nikhil", "age": 41, "weight": 89},
    {"name": "Priya", "age": 24, "weight": 54},
    {"name": "Arjun", "age": 37, "weight": 78},
    {"name": "Fathima", "age": 31, "weight": 66},
    {"name": "Vikram", "age": 45, "weight": 92},
    {"name": "Sneha", "age": 27, "weight": 60}
]

print(type(data))
print(30*'-')
# print(list(data[0].keys()))
print(30*'-')
genders = ['M', 'F', 'M', 'F', 'M', 'F', 'M', 'F', 'M', 'F']

for row, gender in zip(data, genders):
    row['Gender'] = gender

# print(list(data[0].keys()))

for row in data:
    # print(list(row.values()))
    print()

data[1].update({"name":"Sameer"})

print(30*'-')

for row in data:
    print(list(row.values()))
    print()

print(list(data[0].keys()))

print(data[0]['weight'])

for row in data[0].keys():
    print((row))


for person in data:
    print(person)

weights = [person['weight'] for person in data]
print(weights)
print(f'min weight: {min(weights)}')
print(f'max weight: {max(weights)}')
avg_wgt = sum(weights)/len(weights)
print(avg_wgt)

'''
use case : find running instances and stop them
json response from server : dict
'''

data = {
  "request_id": "req-99482a-cloud",
  "region": "ap-south-1",
  "timestamp": "2026-11-15T15:30:00Z",
  "instances": [
    {
      "instance_id": "i-0a1b2c3d4e5f001",
      "name": "prod-web-server-01",
      "type": "t3.large",
      "status": "running",
      "ip_address": "192.168.1.10",
      "cpu_utilization": 72.4,
      "uptime_hours": 145
    },
    {
      "instance_id": "i-0a1b2c3d4e5f002",
      "name": "staging-api-node",
      "type": "t3.medium",
      "status": "stopped",
      "ip_address": "192.168.1.15",
      "cpu_utilization": 0.0,
      "uptime_hours": 0
    },
    {
      "instance_id": "i-0a1b2c3d4e5f003",
      "name": "analytics-worker-01",
      "type": "m5.xlarge",
      "status": "running",
      "ip_address": "192.168.1.14",
      "cpu_utilization": 18.2,
      "uptime_hours": 48
    },
    {
      "instance_id": "i-0a1b2c3d4e5f004",
      "name": "dev-db-replica",
      "type": "r5.large",
      "status": "pending",
      "ip_address": "192.168.1.19",
      "cpu_utilization": 5.0,
      "uptime_hours": 0
    },
    {
      "instance_id": "i-0a1b2c3d4e5f005",
      "name": "legacy-auth-service",
      "type": "t3.small",
      "status": "running",
      "ip_address": "192.168.1.22",
      "cpu_utilization": 3.1,
      "uptime_hours": 612
    },
    {
      "instance_id": "i-0a1b2c3d4e5f006",
      "name": "backup-cron-runner",
      "type": "t3.micro",
      "status": "terminated",
      "ip_address": "192.168.1.21",
      "cpu_utilization": 0.0,
      "uptime_hours": 0
    }
  ]
}
running_instances = []
total_count = 0
running_count=0
for instance in data['instances']:
  instance_id = instance['instance_id']
  total_count+=1
  status = instance['status']
  if status == 'running':
      running_instances.append(instance_id)
      running_count+=1
print('total:' , total_count)
print('running:' , running_count)

for run in running_instances:
  print(run)