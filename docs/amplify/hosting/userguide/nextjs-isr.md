---
source_url: https://docs.aws.amazon.com/amplify/hosting/userguide/nextjs-isr.html
---

**Looking for the latest AWS Amplify?** We recommend using the latest AWS Amplify for new web app deployments. To get started, see the [AWS Amplify User Guide](https://docs.aws.amazon.com/amplify/latest/userguide/welcome.html).

# Incremental Static Regeneration (ISR) and data revalidation for Next.js apps

Incremental Static Regeneration (ISR) lets a Next.js app update static pages after you build and deploy the app, without rebuilding the entire site. With time-based ISR, Next.js regenerates a static page in the background on an interval that you define. This combines the speed of static site generation (SSG) with periodic content freshness.

Amplify Hosting compute supports time-based ISR for apps built with Next.js versions 12 through 15.

## Using time-based ISR
<a name="using-time-based-isr"></a>

With the Next.js Pages Router, you return the `revalidate` option from the `getStaticProps` function. The `revalidate` value sets the interval, in seconds, after which Next.js regenerates the page. In the following example, Next.js regenerates the page at most once per hour (3600 seconds).

```javascript
export async function getStaticProps() {
  const res = await fetch('https://api.example.com/posts');
  const posts = await res.json();

  return {
    props: {
      posts,
    },
    // Regenerate the page at most once every 3600 seconds (1 hour)
    revalidate: 3600,
  };
}
```

If your app uses the Next.js App Router (the app directory introduced in Next.js 13), use the standard time-based equivalents. You can export a `revalidate` constant from a route segment, for example `export const revalidate = 3600`. You can also set the time-based `revalidate` option on an individual request, for example `fetch(url, { next: { revalidate: 3600 } })`.

## Unsupported: on-demand revalidation and streaming
<a name="unsupported-ondemand-streaming"></a>

Amplify Hosting compute supports only time-based ISR. It doesn't support On-Demand ISR, which is also called on-demand revalidation. If your app calls the Next.js `res.revalidate()` method, or the App Router `revalidatePath()` or `revalidateTag()` APIs, those pages don't revalidate on demand on Amplify. Instead, use the time-based `revalidate` option to keep your pages fresh on a schedule. For more information, see [On-Demand Incremental Static Regeneration isn't working for my app](troubleshooting-SSR.md#on-demand-isr-not-supported).

Amplify Hosting compute also doesn't support Next.js streaming (streaming SSR). It doesn't support the `unstable_after` API, an experimental feature released with Next.js 15.

The latest AWS Amplify supports on-demand revalidation and response streaming for Next.js apps. For more information, see [Using incremental static regeneration (ISR)](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-amplify-support.html#ssr-amplify-support-isr) in the *AWS Amplify User Guide*.
