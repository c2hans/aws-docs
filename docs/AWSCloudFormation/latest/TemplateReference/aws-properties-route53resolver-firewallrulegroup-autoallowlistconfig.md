---
source_url: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-route53resolver-firewallrulegroup-autoallowlistconfig.html
---

This is the new *CloudFormation Template Reference Guide*. Please update your bookmarks and links. For help getting started with CloudFormation, see the [AWS CloudFormation User Guide](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/Welcome.html).

# AWS::Route53Resolver::FirewallRuleGroup AutoAllowlistConfig

The configuration for an AutoAllowlist firewall rule, which observes the DNS traffic of the VPCs that use the rule group, through a rule group association or a Route 53 Profile. The rule allows the domains on its managed domain list. When you create the rule, DNS Firewall seeds the observed domains from the look-back window of each VPC. After that, a domain can be listed as observed when any DNS Firewall rule blocks a query for it from a VPC that uses the rule group, including rules in other rule groups, so place a rule that blocks the domains you haven't approved after the AutoAllowlist rule. Place rules that block known threats before the AutoAllowlist rule, because an observed domain can be one that a threat protection rule blocked. DNS Firewall keeps up to 10,000 domains in each status for a rule, so while a status is full, a newly blocked domain might not be listed. For more information, see [Considerations for Automated Allowlists](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/firewall-advanced-automated-allowlists.html#firewall-advanced-automated-allowlists-considerations) in the *Amazon Route 53 Developer Guide*. To review the observed domains, call ListFirewallRuleDomains. To approve or deny them, call UpdateFirewallDomains on the rule's managed domain list.

An AutoAllowlist rule uses the `ALLOW` action, applies to all query types, and always inspects redirection domains. You can't set `Qtype`, `FirewallDomainRedirectionAction`, `BlockResponse`, or the DNS Firewall Advanced settings on it. A rule group can contain one AutoAllowlist rule. For an AutoAllowlist rule, set `Action` to `ALLOW`. DNS Firewall rejects `BLOCK` and `ALERT`, both when you create the rule and when you update it.

A new AutoAllowlist rule has status `CREATING` while DNS Firewall reads the look-back window of each VPC that uses the rule group, which can take days for a rule group that thousands of VPCs use. Until the status is `COMPLETE`, the observed domains and request counts are partial and UpdateFirewallRule rejects the rule. You can approve, remove, and deny domains while the rule is `CREATING`, except while its managed domain list has status `IMPORTING`.

## Syntax
<a name="aws-properties-route53resolver-firewallrulegroup-autoallowlistconfig-syntax"></a>

To declare this entity in your CloudFormation template, use the following syntax:

### JSON
<a name="aws-properties-route53resolver-firewallrulegroup-autoallowlistconfig-syntax.json"></a>

```json
{
  "[AutoAllowlistFirewallDomainListId](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-autoallowlistfirewalldomainlistid)" : {{String}},
  "[ImportFromFirewallDomainListId](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-importfromfirewalldomainlistid)" : {{String}},
  "[InitialDataTimeframeHours](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-initialdatatimeframehours)" : {{Integer}}
}
```

### YAML
<a name="aws-properties-route53resolver-firewallrulegroup-autoallowlistconfig-syntax.yaml"></a>

```yaml
  [AutoAllowlistFirewallDomainListId](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-autoallowlistfirewalldomainlistid): {{String}}
  [ImportFromFirewallDomainListId](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-importfromfirewalldomainlistid): {{String}}
  [InitialDataTimeframeHours](#cfn-route53resolver-firewallrulegroup-autoallowlistconfig-initialdatatimeframehours): {{Integer}}
```

## Properties
<a name="aws-properties-route53resolver-firewallrulegroup-autoallowlistconfig-properties"></a>

`AutoAllowlistFirewallDomainListId`  <a name="cfn-route53resolver-firewallrulegroup-autoallowlistconfig-autoallowlistfirewalldomainlistid"></a>
The ID of the managed domain list that DNS Firewall creates and maintains for this AutoAllowlist rule. The list is named `AutoAllowlist - ` followed by the rule name, cut to 64 characters, and is renamed when you rename the rule. DNS Firewall returns this value in responses. You can't set it.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`ImportFromFirewallDomainListId`  <a name="cfn-route53resolver-firewallrulegroup-autoallowlistconfig-importfromfirewalldomainlistid"></a>
The ID of a domain list whose domains DNS Firewall copies into the AutoAllowlist rule's managed domain list after you create the rule. You must own the source list, and it must be in `COMPLETE` status, in the same Region, and not a managed or AutoAllowlist list. DNS Firewall reads the source list while the copy runs, so don't change or delete it until the managed list's status is no longer `IMPORTING`. A change made to the source list during the copy can be reflected in the managed list, and deleting the source list fails the copy. The managed list then has status `COMPLETE`, or `COMPLETE_IMPORT_FAILED` if the copy failed. DNS Firewall uses this value only when you create the rule.
*Required*: No
*Type*: String
*Minimum*: `1`
*Maximum*: `64`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)

`InitialDataTimeframeHours`  <a name="cfn-route53resolver-firewallrulegroup-autoallowlistconfig-initialdatatimeframehours"></a>
The look-back window, in hours, of historical DNS traffic that DNS Firewall uses to seed the initial set of observed domains when you create the rule. Valid values are from `1` to `168` (7 days). You can't change this value after you create the rule.
*Required*: Yes
*Type*: Integer
*Minimum*: `1`
*Maximum*: `168`
*Update requires*: [No interruption](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-update-behaviors.html#update-no-interrupt)
