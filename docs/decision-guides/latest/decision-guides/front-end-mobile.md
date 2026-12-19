---
source_url: https://docs.aws.amazon.com/decision-guides/latest/decision-guides/front-end-mobile.html
---

# Choosing AWS frontend web and mobile services

**Taking the first step**

|  |  |
| --- |--- |
| **Time to read** | 14 minutes |
| **Purpose** | Help determine which AWS services to use when building your web or mobile application. |
| **Last updated** | December 18, 2026 |
| **Services covered** |  +  [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html) <br />+  [Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html) <br />+  [AWS AppSync](https://docs.aws.amazon.com/appsync/latest/devguide/what-is-appsync.html) <br />+  [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html) <br />+  [AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/welcome.html) <br />+  [Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/welcome.html) <br />+  [AWS End User Messaging](https://docs.aws.amazon.com/sms-voice/latest/userguide/what-is-sms-mms.html) <br />+  [Amazon Simple Email Service](https://docs.aws.amazon.com/ses/latest/dg/getting-started.html) <br />+  [Connect Customer](https://docs.aws.amazon.com/connect/latest/adminguide/enable-outbound-campaigns.html)   |

## Introduction
<a name="intro"></a>

AWS offers purpose-built tools and services to support frontend development workflows for web application developers. These developers use JavaScript frameworks such as React, Next.js, Vue, Angular, Astro, and Svelte. You can use these tools to develop, deploy, test, operate, and monitor your app.

In addition to using these services and tools to develop your app, you can:
+ Take advantage of a built-in software development lifecycle
+ Host your app globally
+ Combine these tools with other AWS services for storage, caching, authorization, and other components of your app

This decision guide helps you ask the right questions to build your web or mobile app on AWS. It explores how to articulate your business requirements and guides you through the architecture and hosting decisions you’ll need to make as you use AWS services to build your app.

## Understand
<a name="understand"></a>

Modern web and mobile apps require high performance and an engaging user experience. In addition, you probably have your own set of business requirements that support or extend upon these common needs. Along the app lifecycle, you develop, deliver, test, and monitor your app, and engage with end users, as shown in the following image.

![Four lifecycle stages for AWS frontend and mobile services. Develop: AWS Amplify, AWS AppSync, and Amazon API Gateway. Deliver: AWS Amplify. Test and Monitor: AWS Device Farm and Amazon CloudWatch. Engage: AWS End User Messaging, Amazon SES, Connect Customer, and Amazon Location Service.](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/images/front-end-mobile-services.png)

AWS offers a variety of services to support each stage of this lifecycle. The following provides a high-level description of these services. Later, this document guides you through choosing which services you want to use.

**What AWS services can you use to develop your app frontend and connect it to APIs?**

|  |  |  |
| --- |--- |--- |
| [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html)<br />AWS service for frontend developers to build fullstack web apps. Amplify provides an optional managed backend for your app, including a managed PostgreSQL database, user sign-in, and a Data API. For native and cross-platform mobile apps, you can use Amplify Gen 2. | [AWS AppSync](https://docs.aws.amazon.com/appsync/latest/devguide/what-is-appsync.html)<br />Fully managed API service for GraphQL and real-time Pub/Sub APIs. | [Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)<br />AWS service for creating, publishing, maintaining, monitoring, and securing REST, HTTP, and WebSocket APIs. |

**What AWS services can you use to deliver your app frontend?**

|  |
| --- |
| [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html)<br />Fully managed hosting service for fullstack web apps. Amplify builds and deploys your app from a Git repository with built-in CI/CD workflows, and offers flexible deployment options such as custom pipelines, monorepos, or multiple repos. |

**What AWS services can you use to test and monitor your app frontend?**

|  |  |
| --- |--- |
| [AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/welcome.html)<br />App testing service. You can test your web and mobile apps across desktop browsers and real mobile devices hosted in the AWS Cloud. | [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)<br />AWS service that collects and visualizes logs and metrics from your app hosted in the AWS Cloud. |

**What AWS services can you use to engage with end users?**

|  |
| --- |
| [AWS End User Messaging](https://docs.aws.amazon.com/sms-voice/latest/userguide/what-is-sms-mms.html)<br />AWS service that helps you send SMS, MMS, RCS, voice, WhatsApp, and push messages to your end users. To set up push, see [Get started with AWS End User Messaging Push](https://docs.aws.amazon.com/end-user-messaging/latest/userguide/push-get-set-up.html).<br />[Amazon Simple Email Service](https://docs.aws.amazon.com/ses/latest/dg/getting-started.html)<br />AWS service that helps you send marketing and transactional email to your end users.<br />[Outbound campaigns](https://docs.aws.amazon.com/connect/latest/adminguide/enable-outbound-campaigns.html)<br />A feature of Connect Customer that helps you design customer journeys and run outbound campaigns across voice, SMS, and email.<br />[Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/getting-started.html)<br />AWS service that helps you add maps, places search, and tracking to your app so you can engage users with location-based features. |

## Consider
<a name="consider"></a>

It's important that you choose the frontend web and mobile services that best meet your needs. But how do you articulate those needs and then map them to the services that fit? The following table is designed to help you do just that.

------
#### [ Business requirements ]

To make a great choice about the services you’ll need for your app, you’ll need to answer a few questions about your business requirements first.
+ **Why are you building it?** Articulate the business need that you’re trying to meet by creating your app. This informs your choices about services.
+ **What capabilities will your app users need?** The answer to this question might be a roadmap, where you have a minimum set of launch features and then plan for when to add new capabilities.
+ **Where will your customers be using this app?** If your users are international, you might need to offer specific features and plan for associated regulatory considerations.
+ **When and how will users need to access data from the app?** This will have implications for when and how the data is both stored and accessed.

These are just a few of the questions that you might ask to articulate your business requirements. Each answer will help you explore the other criteria involved in your choice.

------
#### [ Framework ]

**Are you developing an app for web or mobile?** Your answer will guide your choices in design and tooling. In addition, your answers to the business requirements questions on the previous tab will guide and inform your decision about which development framework you want to use.

If you are developing:
+ A **web app**, consider the frontend JavaScript framework you will be using. Common examples are React, Next.js, Vue, Angular, Astro, and Svelte.
+ A **mobile app**, your choice of framework will depend on which mobile operating system you're developing for – including popular choices such as Android, iOS, or Unity.

Your choice of framework is important, but it’s worth noting that it might actually not be a choice. In many cases, your business requirements will indicate that you need to develop for both. For example, if your app is designed to host an online store, you’ll likely want customers to be able to access it with a mobile app and on the web.

------
#### [ Hosting strategy ]

To keep your app’s asset delivery times quick, you’ll want to **host your static assets close to your users**. Consider using [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html). With Amplify, you can host static and server-side rendered apps on infrastructure powered by Amazon CloudFront with hundreds of points of presence globally, and Amplify detects your framework automatically.

With Amplify, you can host frameworks such as:
+ Client-side rendered (CSR) apps, including frameworks such as React, Angular, and Vue
+ Server-side rendered (SSR) apps, including frameworks such as Next.js and Nuxt
+ Static site generated (SSG) apps, including frameworks such as Gatsby, Eleventy, Hugo, VuePress, and Jekyll

------
#### [ Data querying ]

You’ll probably design an [application programming interface](https://aws.amazon.com/what-is/api/) (API) to allow users to query data for your app on AWS. You can use GraphQL or REST. The key [differences between these two approaches](https://aws.amazon.com/compare/the-difference-between-graphql-and-rest/) are:
+ **GraphQL** is an API query language that defines specifications of how a client application should request data from a remote server. For frontend development, AWS AppSync supports GraphQL.
+ **REST** enables client applications to exchange data with a server using HTTP verbs, which is the standard communication protocol of the internet. For frontend development, AWS Amplify, Amazon API Gateway, and [AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/welcome.html) together support REST.

[GraphQL speeds up application development](https://aws.amazon.com/graphql/guide/) by providing a single endpoint to query and update data from multiple databases, microservices, and APIs. It can improve your performance by making fewer network requests to query data from the backend and reduces the amount of data sent to web and mobile clients.

------
#### [ Client-server communication models ]

Another key consideration is **how your client will communicate with your server**—and how quickly. Consider how often your client will request or need data, and how fresh that data needs to be. You'll likely communicate using one of two common scenarios:
+ **In real time** – If you need real-time or near real-time communication, such as with a chat app or a dashboard for monitoring IoT device health, consider using the following communication models:
  + Constantly active WebSockets, such as [AWS AppSync Events](https://docs.aws.amazon.com/appsync/latest/eventapi/event-api-welcome.html), [AWS AppSync GraphQL subscriptions](https://docs.aws.amazon.com/appsync/latest/devguide/aws-appsync-real-time-data.html), or [Amazon API Gateway WebSocket APIs](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-websocket-api.html)
  + Very frequent timed polling

  Keep in mind that these options require more battery life and memory usage, so they’ll probably increase your cost.
+ **Not in real time** – If it doesn’t significantly degrade usability for your users to refresh their view manually, or if you need new data loaded only on application or view entry, consider a simple **unidirectional** communication model.

Your choice will help guide you when you start looking at the capabilities of each AWS frontend web and mobile service.

------
#### [ Database services ]

Consider what kind of **database** best supports your use case. If you have flexibility in choosing your database, consider what native integrations exist with AWS services. For example, AWS AppSync natively supports integration with [Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Introduction.html) and [Amazon Aurora Serverless](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-serverless-v2.html). Read [Choosing an AWS database service](https://docs.aws.amazon.com/decision-guides/latest/databases-on-aws-how-to-choose/databases-on-aws-how-to-choose.html) for more information about the database options that AWS offers.

AWS Amplify (Amplify Gen 3) includes a built-in managed PostgreSQL database that you can provision as part of your app's backend. The backend also provides sign-in and a Data API. Consider this managed database when you choose a database for an Amplify app.

Your database selection might not be an option. If this is the case, consider how to connect your existing database to the AWS services for building and deploying your app.

------
#### [ User profile ]

**Do you want users to have access to their data when they're offline?** If so, you might want to build offline support for the app and asynchronous data loading into the app to help users get what they need in near real time.

**Where will your users be located when they use your app?** Consider where your app users will need to access their data. If you plan to support users globally or in a specific locale, that information will help you plan your latency and your required points of presence.

In addition, you might consider adding geospatial data and location functionality to your app. You can use [Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/welcome.html), for example, to add capabilities to your app such as maps, points of interest, geocoding, routing, geofences, and tracking.

------
#### [ Development strategy ]

When building apps on AWS, you can use a [serverless](https://aws.amazon.com/serverless/) approach or [containers](https://aws.amazon.com/containers/) approach. Overall, building serverless-first helps you harness more efficiency in the cloud, while a containers approach gives you more control. This guide focuses on a **serverless** development strategy.

Your development strategy might not be initially a choice if it’s already determined in your business requirements. If you’re planning to use a containers approach, see [Containers at AWS](https://aws.amazon.com/containers/) for resources.

------

## Choose
<a name="choose"></a>

Now that you know the criteria for evaluating your options, you're ready to choose which AWS frontend web and mobile service or services might be a good fit for your organizational requirements.

The following table highlights which services are optimized for which circumstances. Use the table to help determine which services might best fit your organization and use case.

- **Develop**
  - **Capabilities:** Develop and host a fullstack web app with a managed PostgreSQL database, user sign-in, and a Data API. / **AWS tools and services:** [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html)
  - **Capabilities:** Develop native or cross-platform mobile apps for Android, iOS, Flutter, or React Native with authentication, storage, and GraphQL data. / **AWS tools and services:** [Amplify Gen 2](https://docs.amplify.aws/)
  - **Capabilities:** Connect your frontend to data sources by using GraphQL and real-time Pub/Sub APIs. / **AWS tools and services:** [AWS AppSync](https://docs.aws.amazon.com/appsync/latest/devguide/what-is-appsync.html)
  - **Capabilities:** Connect your frontend to backend services by using REST, HTTP, or WebSocket APIs. / **AWS tools and services:** [Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/welcome.html)

- ** Deliver **
  - **Capabilities:** Deliver your app using a Git-based workflow. Connect repositories from GitHub and GitLab.
  - **AWS tools and services:** [AWS Amplify](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html)

- **Test and monitor**
  - **Capabilities:** Test your app by using automated testing or remote access. / **AWS tools and services:** [AWS Device Farm](https://docs.aws.amazon.com/devicefarm/latest/developerguide/welcome.html)
  - **Capabilities:** Monitor app health with traces, metrics, logs, alarms, and other resources. / **AWS tools and services:** [Amazon CloudWatch](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html)

- ** Engage **
  - **Capabilities:** Engage with customers by designing user journeys and analyzing user behavior. / **AWS tools and services:** [Connect Customer](https://docs.aws.amazon.com/connect/latest/adminguide/enable-outbound-campaigns.html)<br />[AWS End User Messaging](https://docs.aws.amazon.com/sms-voice/latest/userguide/what-is-sms-mms.html)<br />[Amazon Simple Email Service](https://docs.aws.amazon.com/ses/latest/dg/getting-started.html)
  - **Capabilities:** Use maps, points of interest, geocoding, and tracking to target your audience. / **AWS tools and services:** [Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/welcome.html)

## Use
<a name="use"></a>

You should now have a clear understanding of what each AWS front-end web and mobile service (and the supporting AWS tools and services) does—and which might be right for you.

To explore how to use and learn more about each of these services, we have provided a pathway to explore how they work. The following section provides links to in-depth documentation, hands-on tutorials, and resources to get you started.

------
#### [ AWS Amplify ]
+ **Getting started with AWS Amplify**

  Learn how to build, deploy, host, and scale a modern web app.

  [Get started with the tutorial](https://docs.aws.amazon.com/amplify/latest/userguide/getting-started.html)

------
#### [ AWS AppSync ]
+ **Getting started with AWS AppSync**

  Use the AWS AppSync console to launch a sample event app schema, automatically provision a DynamoDB data source and connect resolvers, write GraphQL queries and mutations, and use the API in a sample app.

  [Explore the guide](https://docs.aws.amazon.com/appsync/latest/devguide/quickstart.html)
+ **GraphQL Real-time Race workshop**

  Build a fully functioning application for a fast-paced sports event called the GraphQL Real-time Race. Connect the frontend of your application to a robust, performant cloud-enabled backend that delivers real-time updates.

  [Explore the workshop](https://pages.awscloud.com/GLOBAL_OTT_WEBINAR_2021-VW-s16-MBL-DG-OPS_GraphQL-Virtual-Workshop.html)
+ **AWS AppSync immersion day workshop**

  Manage the service in the AWS Management Console and deploy advanced functionality using the AWS Cloud Development Kit (AWS CDK).

  [Explore the workshop](https://catalog.us-east-1.prod.workshops.aws/workshops/67662c95-2007-4281-ae51-5313cd7caa67/en-US)
+ **GraphQL decision guide**

  Determine if GraphQL is right for your organization.

  [Explore the guide](https://aws.amazon.com/graphql/guide/)

------
#### [ Amazon API Gateway ]
+ **Getting started with the REST API console**

  Create a serverless REST API using the API Gateway REST API console. This exercise takes less than 20 minutes to complete, and is possible within the AWS Free Tier.

  [Explore the guide](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started.html)
+ **Build an API Gateway REST API with HTTP integration**

  Build an API with HTTP proxy integration or the HTTP custom integration.

  [Get started with the tutorial](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-http-integrations.html)
+ **Build an API Gateway REST API with Lambda integration**

  Build an API with Lambda proxy integration or Lambda non-proxy integration.

  [Get started with the tutorial](https://docs.aws.amazon.com/apigateway/latest/developerguide/getting-started-with-lambda-integration.html)
+ **Use API Gateway for creating endpoints to support your microservices**

  [Explore the guide](https://docs.aws.amazon.com/prescriptive-guidance/latest/choosing-the-right-aws-service-for-your-microservice-endpoints/api-gateway.html)

------
#### [ Amazon CloudWatch ]
+ **Getting started with Amazon CloudWatch**

  Use the CloudWatch console to see key metrics from all AWS services, and focus on specific metrics and alarms.

  [Explore the guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/GettingStarted.html)
+ **Analyzing log data with CloudWatch Logs Insights**

  Use CloudWatch Logs Insights to search and analyze your log data. Query for operational issues, identify potential causes, and validate deployed fixes.

  [Explore the guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/AnalyzingLogData.html)
+ **Using CloudWatch anomaly detection**

  Enable anomaly detection that continuously analyzes you app's metrics, determines baselines, and surfaces anomalies with minimal user intervention.

  [Explore the guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Anomaly_Detection.html)
+ **Using Amazon CloudWatch dashboards**

  Use CloudWatch dashboards to monitor your resources in a single view, and create customized views of the metrics and alarms for your AWS resources.

  [Explore the guide](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Dashboards.html)

------
#### [ AWS Device Farm ]
+ **Getting started with AWS Device Farm**

  Use AWS Device Farm to test a native Android or iOS app. Create a project, upload an `.apk` or `.ipa` file, run a suite of standard tests, and then view the results.

  [Explore the guide](https://docs.aws.amazon.com/devicefarm/latest/developerguide/getting-started.html)
+ **AWS Device Farm test devices list**

  View a list of devices available for testing on AWS Device Farm.

  [Explore the list](https://aws.amazon.com/device-farm/device-list/)
+ **Access your private network from real mobile devices using AWS Device Farm**

  Use the VPC-ENI connectivity feature of AWS Device Farm to connect to a web application that is hosted in Amazon VPC.

  [Read the blog](https://aws.amazon.com/blogs/mobile/access-your-private-network-from-real-mobile-devices-using-aws-device-farm/)

------
#### [ Amazon Location Service ]
+ **Get started with Amazon Location Service**

  Add a map and the ability to search for a location to your web app.

  [Build a web app with Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/getting-started.html)
+ **Build a mobile app with Amazon Location Service**

  Add a map and the ability to search for a location to your Android or iOS app.

  [Build a mobile app with Amazon Location Service](https://docs.aws.amazon.com/location/latest/developerguide/getting-started.html)
+ **Amazon Location Service API Playground**

  Experiment with Amazon Location Service API requests, such as geocoding and route calculation, directly in the console.

  [Open the Amazon Location Service API Playground](https://docs.aws.amazon.com/location/latest/developerguide/api-playground.html)
+ **Create a Custom Map Style with Amazon Location Service**

  Style an existing map using Maputnik to help visualize the changes in real-time.

  [Read the blog](https://aws.amazon.com/blogs/mobile/create-a-custom-map-style-with-amazon-location-service/)

------
#### [ End user messaging and engagement ]
+ **Getting started with AWS End User Messaging**

  Register with the SMS, MMS, and RCS channels, request a phone number, and send your first text message to your end users.

  [Explore the guide](https://docs.aws.amazon.com/sms-voice/latest/userguide/getting-started.html)
+ **Get started with AWS End User Messaging Push**

  Set up the push notification channel and send push notifications to your app's end users.

  [Explore the guide](https://docs.aws.amazon.com/end-user-messaging/latest/userguide/push-get-set-up.html)
+ **Get started with AWS End User Messaging Social**

  Connect a WhatsApp Business Account and send your first WhatsApp message to your end users.

  [Explore the guide](https://docs.aws.amazon.com/social-messaging/latest/userguide/getting-started-whatsapp.html)
+ **Getting started with Amazon Simple Email Service**

  Verify an identity, choose a sending method, and send your first email with Amazon SES.

  [Explore the guide](https://docs.aws.amazon.com/ses/latest/dg/getting-started.html)
+ **Set up Connect Customer outbound campaigns**

  Enable outbound campaigns to design customer journeys and reach customers through voice, SMS, and email.

  [Explore the guide](https://docs.aws.amazon.com/connect/latest/adminguide/enable-outbound-campaigns.html)

------

## Explore
<a name="explore"></a>
+ **Architecture diagrams**

  Explore reference architecture diagrams to help you develop, scale, test, and deploy your front-end and mobile applications.

  [ Explore architecture diagrams](https://aws.amazon.com/architecture/?cards-all.sort-by=item.additionalFields.sortDate&cards-all.sort-order=desc&awsf.content-type=content-type%23reference-arch-diagram&awsf.methodology=*all&awsf.tech-category=tech-category%23mobile&awsf.industries=*all&awsf.business-category=*all)
+ **Whitepapers**

  Explore whitepapers to help you get started, learn best practices, and understand your front-end and mobile applications options on AWS.

  [Explore whitepapers ](https://aws.amazon.com/architecture/?cards-all.sort-by=item.additionalFields.sortDate&cards-all.sort-order=desc&awsf.content-type=content-type%23whitepaper&awsf.methodology=*all&awsf.tech-category=tech-category%23mobile&awsf.industries=*all&awsf.business-category=*all)
+ **AWS Solutions**

  Explore vetted solutions and architectural guidance for common use cases for front-end and mobile applications.

  [Explore solutions](https://aws.amazon.com/solutions/app-development/?nc=sn&loc=3&dn=ad)
