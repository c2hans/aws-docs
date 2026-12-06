---
source_url: https://docs.aws.amazon.com/whitepapers/latest/amazon-emr-migration-guide/appendix-c-ldap.html
---

# Appendix C: Sample LDAP Configurations

This appendix provides sample LDAP configurations for an Amazon EMR cluster.

## Example – LDAP configuration for Hadoop group mapping
<a name="appendix-c-hadoop-group-mapping"></a>

The following is a sample Amazon EMR configuration file to set up Hadoop Group Mapping to use LDAP directly. Use this setup for clusters without Kerberos.

```
[
  {
    "classification": "core-site",
    "properties": {
      "hadoop.security.group.mapping.ldap.search.attr.member": "member",
      "hadoop.security.group.mapping.ldap.search.filter.user": "(objectclass=*)",
      "hadoop.security.group.mapping.ldap.search.attr.group.name": "cn",
      "hadoop.security.group.mapping.ldap.base": "dc=corp,dc=emr,dc=local",
      "hadoop.security.group.mapping": "org.apache.hadoop.security.LdapGroupsMapping",
      "hadoop.security.group.mapping.ldap.url": "ldap://<your-ldap-server>",
      "hadoop.security.group.mapping.ldap.bind.password": "<your-bind-password>",
      "hadoop.security.group.mapping.ldap.bind.user": "binduser@corp.emr.local",
      "hadoop.security.group.mapping.ldap.search.filter.group": "(objectclass=*)"
    },
    "configurations": []
  }
]
```

## Example – LDAP configuration for Hue
<a name="appendix-c-hue-ldap"></a>

The following is a sample Amazon EMR configuration file to set up Hue authentication through LDAP.

```
[
  {
    "Classification": "hue-ini",
    "Properties": {},
    "Configurations": [
      {
        "Classification": "desktop",
        "Properties": {},
        "Configurations": [
          {
            "Classification": "auth",
            "Properties": {
              "backend": "desktop.auth.backend.LdapBackend"
            }
          },
          {
            "Classification": "ldap",
            "Properties": {
              "bind_dn": "binduser@corp.emr.local",
              "search_bind_authentication": "false",
              "base_dn": "dc=corp,dc=emr,dc=local",
              "bind_password": "Bind@User123",
              "ignore_username_case": "true",
              "create_users_on_login": "true",
              "ldap_username_pattern": "uid=<username>,cn=users,dc=corp,dc=emr,dc=local",
              "force_username_lowercase": "true",
              "ldap_url": "ldap://172.31.93.167",
              "nt_domain": "corp.emr.local"
            },
            "Configurations": [
              {
                "Classification": "groups",
                "Properties": {
                  "group_filter": "objectclass=*",
                  "group_name_attr": "cn"
                }
              },
              {
                "Classification": "users",
                "Properties": {
                  "user_name_attr": "sAMAccountName",
                  "user_filter": "objectclass=*"
                }
              }
            ]
          }
        ]
      }
    ]
  }
]
```
