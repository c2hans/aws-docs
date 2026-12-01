---
source_url: https://docs.aws.amazon.com/amplify/hosting/userguide/deploy-nextjs-monorepo.html
---

**Looking for the latest AWS Amplify?** We recommend using the latest AWS Amplify for new web app deployments. To get started, see the [AWS Amplify User Guide](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html).

# Deploying a Next.js app in a monorepo

Amplify supports apps in generic monorepos as well as apps in monorepos created using npm workspace, pnpm workspace, Yarn workspace, Nx, and Turborepo. When you deploy your app, Amplify automatically detects the monorepo build framework that you are using. Amplify automatically applies build settings for apps in an npm workspace, Yarn workspace or Nx. Turborepo and pnpm apps require additional configuration. For more information, see [Configuring monorepo build settings](monorepo-configuration.md).

For a detailed Nx example, see the [Share code between Next.js apps with Nx on AWS Amplify Hosting](https://aws.amazon.com/blogs/mobile/share-code-between-next-js-apps-with-nx-on-aws-amplify-hosting/) blog post.
