## Amazon Services 

### priority : Amazon Services

####  1. Amazon s3 (simple storage service) : 
Store the PDF document and other files for ingestion to RAG pipeline.

#### 2. Amaxon EC2 (Elastic Compute cloud)

Host python fastapi and spring boot instance 

#### 3. AWS λ functions (server less function)

Run event-driven functions, document processing and lightweight backend tasks.

#### 4. Amazon RDS (Relational Database)

Store customer, transaction, order and application data.

#### 5. Amazon Dynamo db (structure database)

Store high-volume key-value data, sessions and application state.

#### 6. Amazon ECS and Aamzon EKS

Deploy and scale Docker-based FastAPI or Spring Boot microservices.

#### 7. Aws I am (Identity and access management)

Manage users, roles, policies and permissions for AWS resources.

#### 8. Aws claud watch

Monitor application logs, latency, errors, metrics and alarms.

### Priority 2 – AWS services for GenAI


## GenAI Services

| Service | Purpose in GenAI |
|---------|------------------|
| Amazon Bedrock | Access foundation models |
| Amazon Bedrock Knowledge Bases | Managed RAG |
| Amazon Bedrock Guardrails | Input/output safety controls |
| Amazon OpenSearch Service | Vector and hybrid search |
| Amazon SQS | Asynchronous processing |
| Amazon SNS | Event notifications |
| AWS Secrets Manager | Store API credentials and secrets |
| AWS KMS | Encryption key management |
| Amazon API Gateway | Expose and manage APIs |


#### Amazon bedrock 

Amazon bed rock is a Amazon service which provides models from differenct providers Like Anthropic , open ai and gemini. With the help of these web models and other amazon services Like Amazon s3 (simple storage service), Aws lamda, Ams claoud watch and Aws I am  you can develop a generative app.


<img src="./image/aws_bedrock.png" alt="AWS Bedrock Architecture Overview" width="100%">


#### Important Bedrock capabilities

| Capability | What it does |
|------------|--------------|
| Model invocation | Send prompts and receive model responses |
| Converse API | Common conversational interface across supported models |
| Knowledge Bases | Managed retrieval-augmented generation |
| Guardrails | Apply safety and content controls |
| Agents | Coordinate model reasoning and tool/action execution |
| Model evaluation | Evaluate model performance |
| Prompt management | Manage and version prompts |
| Model customization | Customize supported models for specific use cases |


#### 3. How to build a RAG application using Amazon Bedrock

Imagine a financial company has 10,000 policy documents. Employees ask questions such as:
- What is the refund policy?
- What is the transaction dispute process?
- What documents are required for a chargeback?
You need to build a GenAI application that answers using company documents.

Answer : Step-by-step workflow

1. Upload documents to Amazon S3.
2. Configure the S3 for 10,000 policy documents 
3. AWS bedrock will convert all the documents into chucks. 
4. Aws bedrock will convert all the chucks into vector using the embedding model. 
5.  store the vectors into supported vectors models. such as such as Amazon OpenSearch Serverless.
6. User submits a question through React.
7. FastAPI receives the question.
8. Bedrock Knowledge Bases retrieves relevant document chunks.
9. Retrieved context is sent to the foundation model.
10. The model generates an answer grounded in retrieved context.
11. Return the answer and source citations to the frontend.


##### Important interview distinction:

- **Traditional RAG:** You build the ingestion, chunking, embedding, vector storage and retrieval pipeline yourself.
- **Bedrock Knowledge Bases:** AWS manages much of the RAG infrastructure and retrieval workflow for you, while you configure and control its components.


#### Top ten interview question 

9. Top 10 AWS + Bedrock interview questions
Try answering these in your own words.
1. What is Amazon Bedrock, and how is it different from SageMaker?
2. What is the difference between Bedrock InvokeModel and Converse?
3. How would you implement RAG using Bedrock Knowledge Bases?
4. What is the difference between Bedrock Agents and LangGraph?
5. How do you secure a Bedrock application using IAM?
6. How would you prevent prompt injection using Bedrock Guardrails?
7. What is the difference between EC2, ECS, EKS and Lambda?
8. How would you deploy a FastAPI application on AWS?
9. How do you monitor LLM latency, token consumption and failures?
10. How would you optimize the cost of a production Bedrock application?


## Docker 

**Docker** is a platform used to package an application and its dependencies into a container.

#### Why docker ? 

1. same type of environment during development,testing and production
2. easy deployment 
3. light wait as compare to virtual machine 
4. islocate environment 

Every docker have 
1. Image : Blueprint of an application.
2. Ccotainer : running instance of application
3. Docker files : instrucctuin to install that application
4. Dcoker compose: it run multiple container together

#### kubernets : 
Kubernet is a open soruce platfrom which orchestrate the deployment , testing and production 

1. automate the deployment 
2. re-start the failed container 
3. automatically controll trafic (load balance)
4. support rollout deployment 
5. auto-scale the container 

#### important terma of kubernet 

1. pod : smallest container unit cotains multiple docker image. 
2. Node machine that runs nodea 
3. cluster : collection of multiple notes 
4. Deployment : depy multiple apps 
5. servive : node to the networks 

#### React 
React : It is a javascript based library it is used to build user interface. espacially single page applications. 

compoents 

1. components : resuable ui building blocks 
2. JSK : html type of building block in side javascript function 
3. Probs : pass the data from parents to child 
4. Manage the component state, 
5. Hooks : Manage the component life cycles. 
7. virtual dom : manage the component life cycles. 


```javascript 
function Welcome() {
  return <h1>Hello, Rajendra!</h1>;
}
```
2. TypeScript

TypeScript is a strongly typed programming language built on top of JavaScript.

It adds static type checking to JavaScript, helping catch errors during developme

```
function add(a: number, b: number): number {
  return a + b;
}

console.log(add(10, 20));
```

#### Q: What is the difference between JavaScript and TypeScript, and why would you use TypeScript with React?

Ans :  1. Let's take example of 
``` 
result = 10+"5" 
in javascript it will be 
105 
it is  dynamic type (weak type)
```
let's take same senario 

``` 
result = 10+"5" 
in typescript it will gives type error
it is  strong type
```

``` 
result = 10+"5" 
in java it will gives compilation error
it is  static type
```
So the main differnce between javascript and type script is that type script is strong type. 

2. Type script is build on the top of javascipt 
3. It work better with react. 
4. inbuild types and interfaces 
5. manage ui state with react 


#### What is observability : 

Ans : Understanding the internal health, behaviour of the application by analyzing the output logs, CPU usages 

There are three pillar of observability 

1. Logs : 
what is happeding inside the application. Like some API errors. 
2. Matrics : usages of resources like CPU usage, Memory usage
it  define how the application is efficent. 
3. Tracks : tracks the user request inside the application. 


Aws observability : 

1. claud watch : log, metrices
2. Aws-x-rays : distributed tracing 
3. Cloud Trail : AWS account and API activity audititing 
4. Open telemetry : collect telemetry data 


