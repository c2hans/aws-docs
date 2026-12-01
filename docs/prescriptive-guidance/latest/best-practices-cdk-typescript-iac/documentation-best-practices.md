---
source_url: https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/documentation-best-practices.html
---

# Develop and refine documentation

Documentation is critical to the success of your project. Not only does documentation explain how your code works but it also helps developers better understand the features and functionality of your applications. Developing and refining high-quality documentation can strengthen the software development process, maintain high-quality software, and help with knowledge transfer between developers.

There are two categories of documentation: documentation inside the code and supporting documentation about the code. Documentation inside the code is in the form of comments. Supporting documentation about the code can be README files and external documents. It's not uncommon for developers to think of documentation as overhead, as the code itself is easy to understand. This could be true for small projects, but documentation is crucial for large-scale projects where multiple teams are involved.

We recommend that the author of the code write the documentation, because the author has a good understanding of its functionality. Developers can struggle with the additional overhead of maintaining separate supporting documentation. To overcome this challenge, developers can add comments in the code and extract those comments automatically, so that every version of the code and documentation stays in sync.

Several tools can help developers extract comments from code and generate documentation. This guide focuses on TypeDoc as the preferred tool for AWS CDK constructs.

## Why code documentation is required for AWS CDK constructs
<a name="why-code-documentation-is-required-for-9999999999999999cdk--constructs.bfb484e0-11c5-50ed-9877-9474d73193ec"></a>

Multiple teams in an organization create AWS CDK common constructs and share them across teams. Good documentation helps the consumers of the construct library integrate constructs and build their infrastructure with less effort. Keeping all documents in sync is challenging. We recommend that you maintain the documentation inside the code and extract it by using the TypeDoc library.

## Using TypeDoc with the AWS Construct Library
<a name="using-typedoc-with-the-9999999999999999aws--construct-library.dcf9a733-56c6-5cd0-8549-4d33cdca0e37"></a>

TypeDoc is a document generator for TypeScript. You can use TypeDoc to read your TypeScript source files, parse the comments in those files, and then generate a static site that contains documentation for your code. To integrate TypeDoc with the AWS Construct Library, add the following packages to the `devDependencies` section of your `package.json` file.

```
{

  "devDependencies": {

    "typedoc-plugin-markdown": "^3.11.7",
    "typescript": "~3.9.7"
  },

}
```

To add `typedoc.json` in the CDK library folder, use the following code.

```
{
    "$schema": "https://typedoc.org/schema.json",
    "entryPoints": ["./lib"],
}
```

To generate the README files, run the `npx typedoc` command in the root directory of the AWS CDK construct library project.

TypeDoc generated the following sample document.

![Sample TypeDoc document](https://docs.aws.amazon.com/prescriptive-guidance/latest/best-practices-cdk-typescript-iac/images/guide-img/b7d5d887-7172-4d47-9f1f-1cf7ae181482/images/3525b7c2-7570-4535-90cc-090d8040d9f6.png)

For more information about TypeDoc integration options, see [Doc Comments](https://typedoc.org/guides/doccomments/) in the TypeDoc documentation.
