"""Original offline hands-on practice variants. Never executes learner commands."""
import json,re,collections
from pathlib import Path
R=Path(__file__).resolve().parent
topics=json.loads((R/'topics.json').read_text())
source=(R/'public/programming-expansion.js').read_text()
bank=json.loads(source.split('=',1)[1].rstrip().removesuffix(';'))
out={t:[] for t in topics}
extensions=dict(zip(topics[:30],['py','js','ts','c','cpp','cs','java','go','rs','swift','kt','php','rb','dart','lua','R','scala','pl','sh','ps1','asm','sql','html','html','hs','exs','zig','sol','jl','m']))
# Select 40 per difficulty, cycling through every distinct conceptual family.
# Mask a meaningful operation/keyword when possible, else a concrete data value.
ops=r'\b(?:sum0|sum|reduce|foldl|foldr|fold|map|filter|where|Where|Select|Count|count|length|len|size|sorted|sort|reverse|reversed|min|max|minimum|maximum|slice|take|drop|skip|limit|collect|accumulate|aggregate|substring|replace|div|mod|rem|abs|CASE|WHERE|JOIN|GROUP BY|ORDER BY|HAVING|DISTINCT|SELECT|SUM|AVG|COUNT|MIN|MAX|UNION|COALESCE|NULL|window|OVER|PARTITION BY|ROW_NUMBER|for|while|if|else|return|shl|shr|imul|xor|and|or|mov|add|sub|cmp|lea|checked|selected|disabled|readonly|required|colspan|rowspan|display|width|height|padding|margin|color|border|grid|flex|justify-content|align-items|font-size|font-weight|keyof|extends|infer|Exclude|Pick|Omit|Readonly|Partial|Required|ReturnType)\b'
def mask(code,i):
    hits=list(re.finditer(ops,code))
    if not hits:hits=list(re.finditer(r'(?<![\w.])\d+(?:\.\d+)?(?![\w.])|==|!=|>=|<=|\+|\*|%|&&|\|\|',code))
    if not hits:hits=list(re.finditer(r'\b[A-Za-z_][A-Za-z_0-9]*\b',code))
    if not hits:return None
    h=hits[i%len(hits)]
    return code[:h.start()]+'____'+code[h.end():]
def choices(rows):
    groups=collections.defaultdict(list)
    for row in rows:groups[row['concept']].append(row)
    for i in range(max(map(len,groups.values()))):
        for g in groups.values():
            if i<len(g):yield g[i]
for t in topics[:30]:
    for level in ('easy','medium','hard'):
        count=0
        for i,row in enumerate(choices(bank[t][level])):
            if count>=40:break
            code=row['code'];starter=mask(code,i)
            if not starter or any(r.get('starter')==starter for r in out[t]):continue
            count+=1
            out[t].append(dict(kind='code',file='exercise.'+extensions[t],goal='completion',starter=starter,answers=[code],expected=row['a'],expectedKind=row['kind'],question=row.get('prompts'),concept=row['concept'],level=level))
def terminal(t,concept,en,hy,cmd,output,level='medium',aliases=None):
    out[t].append(dict(kind='terminal',goal='custom',description={'en':en,'hy':hy},concept=concept,level=level,answers=[cmd]+(aliases or []),output=output))
# Ten scenarios in each command family. Names, IDs and outputs are fictional.
for i in range(1,11):
    tag=f'lab{i:02}';profile=f'training-{i:02}';folder=f'/srv/{tag}';file=f'{folder}/report.txt';log=f'{folder}/app.log'
    # POSIX skills common to each Unix-like OS. Package manager extensions differ by distro.
    common=[
      ('Directory listing',f'List hidden files and details in {folder}.',f'Ցուցադրիր {folder} պանակի թաքնված ֆայլերը և մանրամասները։',f'ls -la {folder}',f'total 16\n-rw-r--r-- 1 student staff 1024 report.txt\n-rw-r--r-- 1 student staff 512 .config','easy'),
      ('Disk usage',f'Show the total size of {folder} in human-readable form.',f'Ցուցադրիր {folder} պանակի ընդհանուր չափը ընթեռնելի ձևով։',f'du -sh {folder}',f'{i*4}K\t{folder}','easy'),
      ('Filesystem capacity',f'Show disk capacity for {folder} in human-readable units.',f'Ցուցադրիր {folder} ֆայլային համակարգի ազատ և օգտագործված տարածքը։',f'df -h {folder}',f'Filesystem Size Used Avail Use% Mounted on\n/dev/lab {20+i}G 4G {16+i}G 20% /srv','easy'),
      ('Read first lines',f'Show the first {i+2} lines of {file}.',f'Ցուցադրիր {file} ֆայլի առաջին {i+2} տողը։',f'head -n {i+2} {file}', '\n'.join(f'Report line {j}' for j in range(1,i+3)),'easy'),
      ('Read last lines',f'Show the final {i+1} lines of {log}.',f'Ցուցադրիր {log} մատյանի վերջին {i+1} տողը։',f'tail -n {i+1} {log}','\n'.join(f'INFO sample event {j}' for j in range(1,i+2)),'easy'),
      ('Count lines',f'Count lines in {file}.',f'Հաշվիր {file} ֆայլի տողերը։',f'wc -l {file}',f'{i*12} {file}','easy'),
      ('Search logs',f'Find lines containing WARN in {log}, showing line numbers.',f'Գտիր WARN պարունակող տողերը {log} մատյանում՝ տողի համարներով։',f'grep -n WARN {log}',f'{i*3}:WARN simulated threshold reached','medium'),
      ('Find files',f'Find regular .txt files below {folder}.',f'Գտիր {folder} պանակի ներսում սովորական .txt ֆայլերը։',f"find {folder} -type f -name '*.txt'",f'{file}\n{folder}/notes.txt','medium'),
      ('File type',f'Identify the file type of {file}.',f'Որոշիր {file} ֆայլի տեսակը։',f'file {file}',f'{file}: ASCII text','medium'),
      ('Process inspection',f'Show process information for PID {1000+i}.',f'Ցուցադրիր {1000+i} PID-ով պրոցեսի տեղեկությունը։',f'ps -p {1000+i}',f' PID TTY TIME CMD\n{1000+i} ? 00:00:01 worker','medium'),
      ('Sort data',f'Sort lines in {file} numerically in descending order.',f'Թվային նվազման կարգով դասավորիր {file} ֆայլի տողերը։',f'sort -nr {file}',f'{i+20}\n{i+10}\n{i}','hard'),
      ('Unique values',f'Sort {file} and emit unique lines only.',f'Դասավորիր {file} ֆայլի տողերը և թող միայն եզակի արժեքները։',f'sort -u {file}',f'alpha-{i}\nbeta-{i}\ngamma-{i}','hard')]
    for t in topics[30:40]:
        for row in common:terminal(t,*row)
        pkg=f'lab-tool-{i}'
        if t in ['Linux Mint','Ubuntu','Debian','Kali Linux','Parrot OS']:
            terminal(t,'APT package information',f'Inspect package metadata for {pkg} with APT.',f'APT-ով դիտիր {pkg} փաթեթի տեղեկությունները։',f'apt show {pkg}',f'Package: {pkg}\nVersion: 1.{i}\nDescription: simulated training package')
        elif t=='Fedora':
            terminal(t,'DNF package information',f'Inspect package metadata for {pkg} with DNF.',f'DNF-ով դիտիր {pkg} փաթեթի տեղեկությունները։',f'dnf info {pkg}',f'Name: {pkg}\nVersion: 1.{i}')
        elif t=='Arch Linux':
            terminal(t,'Pacman package information',f'Query installed package {pkg}.',f'Դիտիր տեղադրված {pkg} փաթեթի տվյալները։',f'pacman -Qi {pkg}',f'Name : {pkg}\nVersion : 1.{i}')
        elif t=='FreeBSD':
            terminal(t,'Package information',f'Inspect installed package {pkg}.',f'Դիտիր տեղադրված {pkg} փաթեթի տվյալները։',f'pkg info {pkg}',f'{pkg}-1.{i}: simulated training package')
        elif t=='macOS':
            terminal(t,'System configuration',f'Inspect {file} using BSD stat with its file name format.',f'BSD stat-ով ցուցադրիր {file} ֆայլի անունը։',f"stat -f '%N' {file}",file)
    # AWS CLI: read-only queries against a simulated account, never provisioning.
    region=['us-east-1','us-east-2','us-west-1','us-west-2','eu-west-1','eu-west-2','eu-central-1','ap-southeast-1','ap-northeast-1','ca-central-1'][i-1]
    bucket=f'codeandos-example-{tag}'
    suffix=f' --profile {profile} --region {region}'
    aws=[
      ('EC2 instances','List EC2 instances','Ցուցադրիր EC2 instance-ները','ec2 describe-instances',f'{{"Reservations": [{{"Instances": [{{"InstanceId":"i-{i:017x}","State":{{"Name":"running"}}}}]}}]}}','easy'),
      ('VPC inventory','List VPCs','Ցուցադրիր VPC-ները','ec2 describe-vpcs',f'{{"Vpcs":[{{"VpcId":"vpc-{i:017x}","CidrBlock":"10.{i}.0.0/16"}}]}}','easy'),
      ('Subnets','List subnets','Ցուցադրիր subnet-ները','ec2 describe-subnets',f'{{"Subnets":[{{"SubnetId":"subnet-{i:017x}","CidrBlock":"10.{i}.1.0/24"}}]}}','easy'),
      ('Security groups','Inspect security groups','Դիտիր security group-ները','ec2 describe-security-groups',f'{{"SecurityGroups":[{{"GroupId":"sg-{i:017x}","GroupName":"{tag}"}}]}}','medium'),
      ('EBS volumes','Inspect EBS volumes','Դիտիր EBS volume-ները','ec2 describe-volumes',f'{{"Volumes":[{{"VolumeId":"vol-{i:017x}","Size":{i*8}}}]}}','medium'),
      ('Availability zones','List availability zones','Ցուցադրիր Availability Zone-ները','ec2 describe-availability-zones',f'{{"AvailabilityZones":[{{"ZoneName":"{region}a"}}]}}','easy'),
      ('S3 objects',f'List objects in S3 bucket {bucket}',f'Ցուցադրիր {bucket} S3 bucket-ի օբյեկտները',f's3api list-objects-v2 --bucket {bucket}',f'{{"Contents":[{{"Key":"reports/{tag}.txt","Size":{i*128}}}]}}','medium'),
      ('S3 versioning',f'Inspect versioning of bucket {bucket}',f'Ստուգիր {bucket} bucket-ի versioning-ը',f's3api get-bucket-versioning --bucket {bucket}','{"Status":"Enabled"}','medium'),
      ('Lambda inventory','List Lambda functions','Ցուցադրիր Lambda ֆունկցիաները','lambda list-functions',f'{{"Functions":[{{"FunctionName":"{tag}-handler"}}]}}','medium'),
      ('RDS inventory','List RDS DB instances','Ցուցադրիր RDS տվյալների բազայի instance-ները','rds describe-db-instances',f'{{"DBInstances":[{{"DBInstanceIdentifier":"{tag}-db","DBInstanceStatus":"available"}}]}}','medium'),
      ('CloudWatch metrics','List EC2 metrics in CloudWatch','Ցուցադրիր CloudWatch-ի EC2 metrics-ը','cloudwatch list-metrics --namespace AWS/EC2','{"Metrics":[{"Namespace":"AWS/EC2","MetricName":"CPUUtilization"}]}','hard'),
      ('Identity','Inspect the caller identity using STS','STS-ով ստուգիր ընթացիկ AWS identity-ն','sts get-caller-identity',f'{{"Account":"000000000000","Arn":"arn:aws:iam::000000000000:role/{tag}"}}','easy')]
    for concept,en,hy,cmd,result,level in aws:
        terminal('AWS',concept,f'{en} using profile {profile} and region {region}.',f'{hy}՝ {profile} profile-ով և {region} region-ում։','aws '+cmd+suffix,result,level)
    # Each additional platform has its own CLI scenarios and terminology.
    repo=f'codeandos-training/{tag}';branch=f'feature/{tag}';ns=f'training-{tag}';pod=f'{tag}-web';container=f'{tag}-app';image=f'example/{tag}:v1';work=f'{folder}/infra';addr=f'10.0.{i}.10'
    def group(t,rows):
        for concept,en,hy,cmd,result in rows:terminal(t,concept,en,hy,cmd,result)
    git=[
      ('Status',f'Show short status in repository {folder}.',f'Ցուցադրիր {folder} repository-ի կարճ status-ը։',f'git -C {folder} status --short',' M README.md'),
      ('Log',f'Show the latest {i} one-line commits in {folder}.',f'Ցուցադրիր {folder} repository-ի վերջին {i} commit-ները մեկ տողով։',f'git -C {folder} log --oneline -n {i}',f'abc1234 sample commit {i}'),
      ('Branches',f'List local branches in {folder}.',f'Ցուցադրիր {folder} repository-ի տեղային branch-ները։',f'git -C {folder} branch --list',f'* main\n  {branch}'),
      ('Remotes',f'List remotes with URLs for {folder}.',f'Ցուցադրիր {folder} repository-ի remote URL-ները։',f'git -C {folder} remote -v',f'origin https://example.invalid/{repo}.git (fetch)'),
      ('Unstaged diff',f'View unstaged changes to README.md in {folder}.',f'Դիտիր README.md-ի չstage արված փոփոխությունները {folder} repository-ում։',f'git -C {folder} diff -- README.md','+Updated training notes'),
      ('Staged diff',f'View staged changes in {folder}.',f'Դիտիր {folder} repository-ի staged փոփոխությունները։',f'git -C {folder} diff --cached','+Test fixture'),
      ('Commit details',f'View the latest commit summary in {folder}.',f'Դիտիր {folder} repository-ի վերջին commit-ի ամփոփումը։',f'git -C {folder} show --stat HEAD','README.md | 2 ++'),
      ('Tags',f'List tags in {folder}.',f'Ցուցադրիր {folder} repository-ի tag-երը։',f'git -C {folder} tag --list',f'v1.{i}'),
      ('Current branch',f'Print the current branch in {folder}.',f'Ցուցադրիր ընթացիկ branch-ը {folder} repository-ում։',f'git -C {folder} branch --show-current','main'),
      ('Tracked files',f'List tracked files in {folder}.',f'Ցուցադրիր {folder} repository-ի tracked ֆայլերը։',f'git -C {folder} ls-files','README.md\napp.py'),
      ('Commit comparison',f'List commits in {branch} not on main in {folder}.',f'Ցուցադրիր {branch} branch-ի main-ում բացակայող commit-ները։',f'git -C {folder} log --oneline main..{branch}',f'abc1234 feature {i}'),
      ('Blame',f'Inspect line history for README.md in {folder}.',f'Դիտիր README.md-ի տողերի փոփոխության պատմությունը {folder}-ում։',f'git -C {folder} blame -- README.md','abc1234 (student) Training notes')]
    group('Git',git)
    github=[
      ('Repository',f'View repository {repo} via GitHub CLI.',f'GitHub CLI-ով դիտիր {repo} repository-ն։',f'gh repo view {repo}',f'{repo}\nTraining repository'),
      ('Issues',f'List open issues in {repo}.',f'Ցուցադրիր {repo}-ի բաց issue-ները։',f'gh issue list --repo {repo} --state open',f'{i} OPEN Example issue'),
      ('Issue detail',f'View issue #{i} in {repo}.',f'Դիտիր {repo}-ի #{i} issue-ն։',f'gh issue view {i} --repo {repo}',f'Issue #{i}: simulated task'),
      ('Pull requests',f'List open pull requests in {repo}.',f'Ցուցադրիր {repo}-ի բաց pull request-ները։',f'gh pr list --repo {repo} --state open',f'{i} Example PR OPEN'),
      ('Pull request detail',f'View PR #{i} in {repo}.',f'Դիտիր {repo}-ի #{i} pull request-ը։',f'gh pr view {i} --repo {repo}',f'PR #{i} Example changes'),
      ('PR checks',f'Inspect checks for PR #{i} in {repo}.',f'Դիտիր {repo}-ի #{i} PR-ի checks-ը։',f'gh pr checks {i} --repo {repo}','build pass\ntests pass'),
      ('Workflows',f'List workflows in {repo}.',f'Ցուցադրիր {repo}-ի workflow-ները։',f'gh workflow list --repo {repo}','CI active'),
      ('Actions runs',f'List the latest {i} workflow runs in {repo}.',f'Ցուցադրիր {repo}-ի վերջին {i} workflow run-ը։',f'gh run list --repo {repo} --limit {i}','completed success CI'),
      ('Release list',f'List releases in {repo}.',f'Ցուցադրիր {repo}-ի release-ները։',f'gh release list --repo {repo}',f'v1.{i} Latest'),
      ('Release detail',f'View release v1.{i} in {repo}.',f'Դիտիր {repo}-ի v1.{i} release-ը։',f'gh release view v1.{i} --repo {repo}',f'v1.{i} Training release'),
      ('PR diff',f'Inspect the diff of PR #{i} in {repo}.',f'Դիտիր {repo}-ի #{i} PR-ի diff-ը։',f'gh pr diff {i} --repo {repo}','+example test'),
      ('Issue search',f'List issues containing {tag} in {repo}.',f'Գտիր {repo}-ում {tag} պարունակող issue-ները։',f'gh issue list --repo {repo} --search {tag}',f'{i} {tag} task')]
    group('GitHub',github)
    docker=[
      ('Container logs',f'Show the latest {i} log lines from container {container}.',f'Ցուցադրիր {container} կոնտեյների վերջին {i} log տողերը։',f'docker logs --tail {i} {container}','INFO ready'),
      ('Container details',f'Inspect container {container}.',f'Դիտիր {container} կոնտեյների տվյալները։',f'docker inspect {container}',f'[{{"Name":"/{container}","State":{{"Running":true}}}}]'),
      ('Container processes',f'List processes in {container}.',f'Ցուցադրիր {container} կոնտեյների պրոցեսները։',f'docker top {container}','PID CMD\n1 app'),
      ('Container stats',f'Get one resource-usage snapshot for {container}.',f'Ցուցադրիր {container} կոնտեյների ռեսուրսների մեկ snapshot։',f'docker stats --no-stream {container}','CPU 0.4% MEM 32MiB'),
      ('Container ports',f'Inspect published ports for {container}.',f'Դիտիր {container} կոնտեյների հրապարակված port-երը։',f'docker port {container}','8080/tcp -> 127.0.0.1:8080'),
      ('Container filesystem',f'View changed filesystem paths in {container}.',f'Ցուցադրիր {container} կոնտեյների ֆայլային փոփոխությունները։',f'docker diff {container}','C /app/cache'),
      ('Image details',f'Inspect image {image}.',f'Դիտիր {image} image-ի տվյալները։',f'docker image inspect {image}',f'[{{"RepoTags":["{image}"]}}]'),
      ('Image history',f'View image layers for {image}.',f'Ցուցադրիր {image} image-ի շերտերը։',f'docker history {image}','IMAGE CREATED SIZE\nabc123 1 day ago 15MB'),
      ('Container filter',f'List all containers matching name {container}.',f'Ցուցադրիր {container} անունով բոլոր կոնտեյները։',f'docker ps -a --filter name={container}',f'{container} Up'),
      ('Volume info',f'Inspect volume {tag}-data.',f'Դիտիր {tag}-data volume-ի տվյալները։',f'docker volume inspect {tag}-data',f'[{{"Name":"{tag}-data"}}]'),
      ('Network info',f'Inspect network {tag}-net.',f'Դիտիր {tag}-net network-ի տվյալները։',f'docker network inspect {tag}-net',f'[{{"Name":"{tag}-net"}}]'),
      ('Compose status',f'List services in Compose file {folder}/compose.yaml.',f'Ցուցադրիր {folder}/compose.yaml ֆայլի service-ները։',f'docker compose -f {folder}/compose.yaml ps',f'{container} running')]
    group('Docker',docker)
    kube=[
      ('Pods',f'List pods in namespace {ns}.',f'Ցուցադրիր {ns} namespace-ի pod-երը։',f'kubectl get pods -n {ns}',f'{pod} 1/1 Running'),
      ('Pod details',f'Describe pod {pod} in {ns}.',f'Դիտիր {ns}-ի {pod} pod-ի մանրամասները։',f'kubectl describe pod {pod} -n {ns}','Status: Running'),
      ('Pod logs',f'Show the latest {i} lines of {pod} logs in {ns}.',f'Ցուցադրիր {ns}-ի {pod} pod-ի վերջին {i} log տողը։',f'kubectl logs {pod} -n {ns} --tail={i}','INFO health check passed'),
      ('Deployments',f'List deployments in {ns}.',f'Ցուցադրիր {ns} namespace-ի deployment-ները։',f'kubectl get deployments -n {ns}',f'{tag} 2/2'),
      ('Services',f'List services in {ns}.',f'Ցուցադրիր {ns} namespace-ի service-ները։',f'kubectl get services -n {ns}',f'{tag} ClusterIP 10.96.0.{i}'),
      ('ConfigMaps',f'List ConfigMaps in {ns}.',f'Ցուցադրիր {ns} namespace-ի ConfigMap-ները։',f'kubectl get configmaps -n {ns}',f'{tag}-config 1'),
      ('Events',f'List events in {ns}.',f'Ցուցադրիր {ns} namespace-ի event-ները։',f'kubectl get events -n {ns}','Normal Scheduled'),
      ('ReplicaSets',f'List ReplicaSets in {ns}.',f'Ցուցադրիր {ns} namespace-ի ReplicaSet-ները։',f'kubectl get replicasets -n {ns}',f'{tag}-abc 2 2 2'),
      ('PVCs',f'List persistent volume claims in {ns}.',f'Ցուցադրիր {ns}-ի persistent volume claim-ները։',f'kubectl get pvc -n {ns}',f'{tag}-data Bound'),
      ('Rollout status',f'Check rollout status of deployment {tag} in {ns}.',f'Ստուգիր {ns}-ի {tag} deployment-ի rollout status-ը։',f'kubectl rollout status deployment/{tag} -n {ns}',f'deployment "{tag}" successfully rolled out'),
      ('Rollout history',f'Inspect rollout history of deployment {tag} in {ns}.',f'Դիտիր {ns}-ի {tag} deployment-ի rollout history-ն։',f'kubectl rollout history deployment/{tag} -n {ns}','REVISION CHANGE-CAUSE\n1 initial'),
      ('Ingress',f'List ingress resources in {ns}.',f'Ցուցադրիր {ns} namespace-ի ingress ռեսուրսները։',f'kubectl get ingress -n {ns}',f'{tag} example.invalid')]
    group('Kubernetes',kube)
    terraform=[
      ('Configuration validation',f'Validate configuration in {work} without applying.',f'Առանց փոփոխվելու ստուգիր {work} կոնֆիգուրացիան։',f'terraform -chdir={work} validate','Success! The configuration is valid.'),
      ('Formatting check',f'Check formatting recursively in {work}.',f'Ստուգիր {work} Terraform ֆայլերի ֆորմատը՝ առանց գրելու։',f'terraform -chdir={work} fmt -check -recursive','Formatting check passed'),
      ('Plan',f'Preview changes in {work} with input prompts disabled; do not apply.',f'Դիտիր {work} ենթակառուցվածքի հնարավոր փոփոխությունները առանց apply-ի։',f'terraform -chdir={work} plan -input=false','Plan: 0 to add, 0 to change, 0 to destroy.'),
      ('State list',f'List resource addresses in the state of {work}.',f'Ցուցադրիր {work}-ի state resource-ների հասցեները։',f'terraform -chdir={work} state list','aws_instance.web\naws_vpc.main'),
      ('State resource',f'Inspect resource aws_instance.web in {work} state.',f'Դիտիր {work} state-ի aws_instance.web resource-ը։',f'terraform -chdir={work} state show aws_instance.web','resource "aws_instance" "web" {\n  id = "i-example"\n}'),
      ('Workspace list',f'List workspaces in {work}.',f'Ցուցադրիր {work}-ի workspace-ները։',f'terraform -chdir={work} workspace list','* default\n  staging'),
      ('Workspace current',f'Show active workspace in {work}.',f'Ցուցադրիր {work}-ի ընթացիկ workspace-ը։',f'terraform -chdir={work} workspace show','default'),
      ('Providers',f'List providers used by {work}.',f'Ցուցադրիր {work}-ի provider-ները։',f'terraform -chdir={work} providers','provider[registry.terraform.io/hashicorp/aws]'),
      ('Outputs',f'List Terraform output values in {work} (simulated non-sensitive data).',f'Ցուցադրիր {work}-ի ուսումնական output արժեքները։',f'terraform -chdir={work} output','environment = "training"'),
      ('Output value',f'Inspect environment output in {work}.',f'Դիտիր {work}-ի environment output-ը։',f'terraform -chdir={work} output environment','"training"'),
      ('Plan display',f'Display saved plan training.tfplan in {work}.',f'Դիտիր {work}-ի training.tfplan plan-ը։',f'terraform -chdir={work} show training.tfplan','No changes.'),
      ('Dependency graph',f'Print dependency graph for {work}.',f'Ցուցադրիր {work}-ի կախվածությունների գրաֆը։',f'terraform -chdir={work} graph','digraph G { "aws_instance.web" -> "aws_vpc.main" }')]
    group('Terraform',terraform)
    network=[
      ('Connectivity',f'Test connectivity to training host {addr} using 3 ICMP requests.',f'Ուսումնական {addr} հասցեին ուղարկիր 3 ICMP հարցում։',f'ping -c 3 {addr}','3 packets transmitted, 3 received'),
      ('DNS A record',f'Look up A record for {tag}.example.invalid using dig.',f'dig-ով հարցրու {tag}.example.invalid-ի A գրառումը։',f'dig {tag}.example.invalid A',';; status: NXDOMAIN (training)'),
      ('DNS AAAA',f'Query AAAA record for {tag}.example.invalid.',f'Հարցրու {tag}.example.invalid-ի AAAA գրառումը։',f'dig {tag}.example.invalid AAAA',';; status: NXDOMAIN (training)'),
      ('DNS MX',f'Query MX records for {tag}.example.invalid.',f'Հարցրու {tag}.example.invalid-ի MX գրառումները։',f'dig {tag}.example.invalid MX',';; status: NXDOMAIN (training)'),
      ('Routing decision',f'Inspect Linux route to {addr}.',f'Դիտիր Linux route-ը դեպի {addr}։',f'ip route get {addr}',f'{addr} dev eth0 src 10.0.0.2'),
      ('Interface status',f'Inspect Linux bridge interface br-{tag}.',f'Դիտիր Linux-ի br-{tag} interface-ը։',f'ip link show br-{tag}',f'br-{tag}: UP'),
      ('Interface addresses',f'List addresses on Linux interface br-{tag}.',f'Ցուցադրիր br-{tag} interface-ի IP հասցեները։',f'ip addr show br-{tag}',f'inet 10.0.{i}.1/24'),
      ('HTTP headers',f'Request only HTTP headers from local training port {8000+i}.',f'Պահանջիր միայն HTTP header-ները local {8000+i} port-ից։',f'curl -I http://127.0.0.1:{8000+i}/','HTTP/1.1 200 OK'),
      ('Route table',f'Inspect routes in Linux table {100+i}.',f'Դիտիր Linux routing table {100+i}։',f'ip route show table {100+i}','default via 10.0.0.1 dev eth0'),
      ('Neighbor cache',f'Inspect neighbor cache on br-{tag}.',f'Դիտիր br-{tag} interface-ի neighbor cache-ը։',f'ip neigh show dev br-{tag}',f'{addr} REACHABLE'),
      ('Socket filter',f'Check listening TCP sockets on local port {8000+i} using ss.',f'ss-ով ստուգիր local {8000+i} TCP port-ի լսող socket-ները։',f"ss -ltn 'sport = :{8000+i}'",f'LISTEN 0 128 127.0.0.1:{8000+i}'),
      ('DNS TXT',f'Query TXT record of {tag}.example.invalid.',f'Հարցրու {tag}.example.invalid-ի TXT գրառումը։',f'dig {tag}.example.invalid TXT',';; status: NXDOMAIN (training)')]
    group('Networking',network)
    security=[
      ('SHA-256 integrity',f'Compute SHA-256 of the local sample {file} using Linux sha256sum.',f'Linux sha256sum-ով հաշվիր {file} ֆայլի SHA-256 hash-ը։',f'sha256sum {file}',f'{i:064x}  {file}'),
      ('Checksum verification',f'Verify files listed in {folder}/checksums.sha256.',f'Ստուգիր {folder}/checksums.sha256 ցուցակի ֆայլերի hash-երը։',f'sha256sum -c {folder}/checksums.sha256','report.txt: OK'),
      ('Permissions review',f'Inspect permissions of {file} in long format.',f'Դիտիր {file} ֆայլի permissions-ը։',f'ls -l {file}',f'-rw-r----- student staff {file}'),
      ('Authentication log',f'Find lines containing Failed in training log {log}.',f'Գտիր Failed բառը պարունակող տողերը {log} ուսումնական մատյանում։',f'grep -n Failed {log}','3:Failed training authentication'),
      ('Log count',f'Count lines containing WARN in {log}.',f'Հաշվիր WARN պարունակող տողերը {log} մատյանում։',f'grep -c WARN {log}',str(i)),
      ('Certificate dates',f'Inspect validity dates of local PEM certificate {folder}/cert.pem.',f'Դիտիր {folder}/cert.pem տեղային հավաստագրի վավերականության ժամկետները։',f'openssl x509 -in {folder}/cert.pem -noout -dates','notBefore=Jan 1 00:00:00 2026 GMT\nnotAfter=Jan 1 00:00:00 2027 GMT'),
      ('Certificate issuer',f'Inspect certificate issuer of {folder}/cert.pem.',f'Դիտիր {folder}/cert.pem հավաստագրի issuer-ը։',f'openssl x509 -in {folder}/cert.pem -noout -issuer','issuer=CN=Training CA'),
      ('Certificate fingerprint',f'Print SHA-256 fingerprint of {folder}/cert.pem.',f'Ցուցադրիր {folder}/cert.pem հավաստագրի SHA-256 fingerprint-ը։',f'openssl x509 -in {folder}/cert.pem -noout -fingerprint -sha256','sha256 Fingerprint=00:11:22:33 (simulated excerpt)'),
      ('Account review',f'Inspect Unix account {tag} user and groups.',f'Դիտիր {tag} ուսումնական օգտատիրոջ խմբերը։',f'id {tag}',f'uid={1000+i}({tag}) gid=1000(student)'),
      ('Service logs',f'Read last {i} entries for simulated service {tag}.service.',f'Դիտիր {tag}.service-ի վերջին {i} log գրառումը։',f'journalctl -u {tag}.service -n {i} --no-pager','INFO service healthy'),
      ('File identification',f'Identify the type of local sample {folder}/attachment.bin without executing it.',f'Առանց գործարկելու որոշիր {folder}/attachment.bin ֆայլի տեսակը։',f'file {folder}/attachment.bin','attachment.bin: data'),
      ('World writable review',f'Find regular world-writable files in training directory {folder}.',f'Գտիր {folder} ուսումնական պանակի բոլորի համար գրելի սովորական ֆայլերը։',f'find {folder} -type f -perm -0002',f'{folder}/shared.txt')]
    group('Cybersecurity',security)
    # DevOps rotates across distinct tools in a fictional local deployment.
    devops=[
      ('Git working tree',*git[0][1:]),('Git commit history',*git[1][1:]),('Container logs',*docker[0][1:]),('Container inspection',*docker[1][1:]),('Compose services',*docker[11][1:]),('Kubernetes pods',*kube[0][1:]),('Deployment status',*kube[9][1:]),('Infrastructure validation',*terraform[0][1:]),('Infrastructure preview',*terraform[2][1:]),('CI workflow runs',*github[7][1:]),('Service status',f'Inspect systemd status of {tag}.service.',f'Դիտիր {tag}.service-ի systemd կարգավիճակը։',f'systemctl status {tag}.service','Active: active (running)'),('Service logs',*security[9][1:])]
    group('DevOps',devops)

for t,items in out.items():
    assert len(items)>=100,(t,len(items))
    keys=[x.get('starter',x['answers'][0]) for x in items]
    assert len(keys)==len(set(keys)),(t,len(keys),len(set(keys)))
    assert all(x['answers'] and (x['kind']=='terminal' or '____' in x['starter']) for x in items)
    print(t,len(items))
(R/'public/practice-expansion.js').write_text('const PRACTICE_EXPANSION = '+json.dumps(out,ensure_ascii=False,separators=(',',':'))+';\nfor (const [subject,tasks] of Object.entries(PRACTICE_EXPANSION)) PRACTICE_BANK[subject].push(...tasks);\n',encoding='utf-8')
