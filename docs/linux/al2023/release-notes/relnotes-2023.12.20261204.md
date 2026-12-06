---
source_url: https://docs.aws.amazon.com/linux/al2023/release-notes/relnotes-2023.12.20261204.html
---

# Amazon Linux 2023 version 2023.12.20261204 release notes

These are the release notes for Amazon Linux 2023 (AL2023) version 2023.12.20261204.

**Contents**
+ [Release Summary](#release-summary-2023.12.20261204)
+ [Repository Updates](#repository-updates-2023.12.20261204)
  + [Core New Packages](#amis-2023.12.20261204.Core-New-Packages)
  + [Core Updated Packages](#amis-2023.12.20261204.Core-Updated-Packages)
  + [Nvidia Updated Packages](#amis-2023.12.20261204.Nvidia-Updated-Packages)
+ [Image Updates](#ami-updates-2023.12.20261204)
  + [Default Kernel 6.18 AMI](#amis-2023.12.20261204.Default-Kernel-6-18-AMI)
  + [Minimal Kernel 6.18 AMI](#amis-2023.12.20261204.Minimal-Kernel-6-18-AMI)
  + [Default Kernel 6.12 AMI](#amis-2023.12.20261204.Default-Kernel-6-12-AMI)
  + [Minimal Kernel 6.12 AMI](#amis-2023.12.20261204.Minimal-Kernel-6-12-AMI)
  + [Default Kernel 6.1 AMI](#amis-2023.12.20261204.Default-Kernel-6-1-AMI)
  + [Minimal Kernel 6.1 AMI](#amis-2023.12.20261204.Minimal-Kernel-6-1-AMI)
  + [Default Container](#amis-2023.12.20261204.Default-Container)
  + [Minimal Container](#amis-2023.12.20261204.Minimal-Container)
+ [Contact us](#amis-2023.12.20261204.contact-us)

## Release Summary
<a name="release-summary-2023.12.20261204"></a>

This release represents an update to the 12th quarterly release of AL2023. AL2023 is the next generation of Amazon Linux. It comes with five years of support and brings features such as deterministic updates and better optimizations for Graviton processors into Amazon Linux. AL2023 is ready for production workloads, and you can start migrating from previous versions of Amazon Linux today.

**Notable updates**
+  New `bpftool` package is added which obsoletes kernel namespaced bpftool packages, namely `kernel-bpftool`, `kernel6.12-bpftool` and `kernel6.18-bpftool`.
+  `elfutils`: `eu-ar` no longer silently zeroes owner UIDs/GIDs larger than 999999. That workaround was added in `0.188-3.amzn2023.0.4`. `eu-ar` now behaves like upstream elfutils and earlier AL2023 releases again: `eu-ar -r` fails with `cannot represent ar_uid` (or `ar_gid`) when a member's owner can't fit in the 6-digit ar header field. To archive such files anyway, use deterministic mode (`eu-ar -rD`).
+  Mercurial now writes explicit parent directory entries in TAR and ZIP exports. Archive entry order and checksums may change. Review any automation that compares them.

**Security updates**
+ For information on the CVEs addressed in this release, see the [ Amazon Linux Security Center](https://alas.aws.amazon.com/alas2023.html).
+ For visibility into the status of CVEs that haven't been addressed yet, see the [ Amazon Linux Security Center](https://explore.alas.aws.amazon.com/).

## Repository Updates
<a name="repository-updates-2023.12.20261204"></a>

### Core New Packages
<a name="amis-2023.12.20261204.Core-New-Packages"></a>

This section provides details about Core New Packages.

| Package |
| --- |
|  nodejs26-26.14.0-1.amzn2023.0.1  |

### Core Updated Packages
<a name="amis-2023.12.20261204.Core-Updated-Packages"></a>

This section provides details about Core Updated Packages.

| Package |
| --- |
|  7zip-26.06-1.amzn2023  |
|  ImageMagick-6.9.13.60-1.amzn2023.0.1  |
|  adcli-0.9.1-10.amzn2023.0.4  |
|  ansible-core-2.15.3-1.amzn2023.0.14  |
|  aws-kinesis-agent-2.1.0-1.amzn2023  |
|  aws-nitro-tpm-tools-2.0.0-1.amzn2023  |
|  aws-workload-credentials-provider-4.0.1-1.amzn2023  |
|  clamav1.4-1.4.7-1.amzn2023.0.1  |
|  clamav1.5-1.5.5-1.amzn2023.0.1  |
|  composer-2.11.3-1.amzn2023.0.1  |
|  crash-9.0.3-1.amzn2023.0.1  |
|  dbus-1.12.28-1.amzn2023.0.2  |
|  device-mapper-multipath-0.8.7-16.amzn2023.0.3  |
|  dotnet10.0-10.0.115-1.amzn2023.0.1  |
|  dotnet8.0-8.0.134-1.amzn2023.0.1  |
|  dotnet9.0-9.0.124-1.amzn2023.0.1  |
|  ec2-hibinit-agent-1.0.13-0.amzn2023  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  edk2-20260508-3.amzn2023  |
|  elfutils-0.188-3.amzn2023.0.5  |
|  evolution-data-server-3.54.3-1.amzn2023.0.3  |
|  firefox-153.8.0-1.amzn2023.0.1  |
|  fontforge-20201107-3.amzn2023.0.7  |
|  freeradius-3.2.5-4.amzn2023.0.2  |
|  freerdp-3.33.1-1.amzn2023  |
|  gdm-47.0-971.amzn2023  |
|  git-lfs-3.8.1-1.amzn2023  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-2.06-61.amzn2023.0.25  |
|  gstreamer1-plugins-good-1.24.10-1.amzn2023.0.12  |
|  haproxy-3.0.31-1.amzn2023.0.2  |
|  javapackages-bootstrap-1.5.0^20220105.git9f283b7-3.amzn2023.0.12  |
|  kernel-6.1.192-240.417.amzn2023  |
|  kernel6.12-6.12.116-143.222.amzn2023  |
|  kernel6.18-6.18.65-130.183.amzn2023  |
|  krb5-1.21.3-8.amzn2023.0.3  |
|  libpng-1.6.37-10.amzn2023.0.14  |
|  libreswan-4.12-3.amzn2023.0.6  |
|  librsvg2-2.59.2-321.amzn2023  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  makedumpfile-1.8.0-1.amzn2023.0.1  |
|  mariadb1011-10.11.20-1.amzn2023.0.1  |
|  mariadb114-11.4.14-1.amzn2023.0.1  |
|  mariadb118-11.8.10-1.amzn2023.0.1  |
|  mariadb123-12.3.4-1.amzn2023.0.1  |
|  mercurial-5.7.1-1.amzn2023.0.5  |
|  mod\_perl-2.0.14-1.amzn2023.0.1  |
|  mod\_security\_crs-4.2.0-1.amzn2023.0.4  |
|  mount-s3-1.25.0-1.amzn2023  |
|  nginx-1.30.8-1.amzn2023.0.1  |
|  nginx-mod-headers-more-0.39-1.amzn2023.0.13  |
|  nginx-mod-njs-1.0.2-1.amzn2023.0.3  |
|  nodejs22-22.23.5-1.amzn2023.0.2  |
|  nodejs24-24.23.0-1.amzn2023.0.1  |
|  nss-3.124.0-7.amzn2023.0.1  |
|  nvme-cli-2.13-1.amzn2023.0.5  |
|  openssl-3.5.8-1.amzn2023.0.5  |
|  papers-47.0-13.amzn2023  |
|  perl-Convert-ASN1-0.37-1.amzn2023.0.1  |
|  perl-Data-Dump-Streamer-2.40-17.amzn2023.0.4  |
|  perl-IO-Socket-SSL-2.075-1.amzn2023.0.4  |
|  perl-Net-DNS-1.58-1.amzn2023.0.1  |
|  pipewire-1.2.7-4.amzn2023.0.6  |
|  python-pillow-9.4.0-2.amzn2023.0.14  |
|  python-virtualenv-20.4.0-3.amzn2023.0.7  |
|  python3.11-3.11.18-1.amzn2023.0.2  |
|  python3.13-3.13.18-1.amzn2023.0.2  |
|  python3.13-tornado-6.4.2-1.amzn2023.0.8  |
|  python3.13-virtualenv-20.21.1-1.amzn2023.0.6  |
|  python3.14-3.14.10-1.amzn2023.0.2  |
|  python3.15-3.15.2-1.amzn2023.0.3  |
|  python3.9-3.9.25-1.amzn2023.0.12  |
|  qemu-11.0.0-6.amzn2023  |
|  rapidjson-1.1.0^20241222git24b5e7a-1.amzn2023  |
|  rsyslog-8.2204.0-3.amzn2023.0.11  |
|  rust-1.100.0-1.amzn2023  |
|  rust-cargo-c-0.10.28-1.amzn2023.0.1  |
|  sqlite-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  tomcat-native-2.0.17-1.amzn2023.0.1  |
|  tomcat10-10.1.62-1.amzn2023.0.1  |
|  tomcat9-9.0.124-1.amzn2023.0.1  |
|  tuned-2.25.1-2.amzn2023.0.3  |
|  unbound-1.17.1-1.amzn2023.0.18  |
|  valkey-9.0.8-1.amzn2023.0.1  |
|  vsftpd-3.0.5-1.amzn2023.0.4  |
|  wireshark-4.6.10-1.amzn2023.0.1  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Nvidia Updated Packages
<a name="amis-2023.12.20261204.Nvidia-Updated-Packages"></a>

This section provides details about Nvidia Updated Packages.

| Package |
| --- |
|  cublas-13.10.1-1  |
|  cublas-cuda-13-13.10.1.6-1  |
|  cublas13-13.10.1-1  |
|  cuda-compat-13-0-580.196.11-1.amzn2023  |
|  cuda-compat-13-2-595.112.13-1.amzn2023  |
|  cuda-compat-13-5-620.70.10-1.amzn2023  |
|  datacenter-gpu-manager-4-core-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda-all-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda11-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda11-cublas-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-cublas-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-curand-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-cusparselt-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-nccl-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda12-ubergemm2-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-cublas-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-curand-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-cusparselt-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-nccl-4.8.0-2  |
|  datacenter-gpu-manager-4-cuda13-ubergemm2-4.8.0-2  |
|  datacenter-gpu-manager-4-dcgmproftesterkernels-4.8.0-2  |
|  datacenter-gpu-manager-4-devel-4.8.0-2  |
|  datacenter-gpu-manager-4-module-config-4.8.0-2  |
|  datacenter-gpu-manager-4-module-diag-4.8.0-2  |
|  datacenter-gpu-manager-4-module-health-4.8.0-2  |
|  datacenter-gpu-manager-4-module-introspect-4.8.0-2  |
|  datacenter-gpu-manager-4-module-nvswitch-4.8.0-2  |
|  datacenter-gpu-manager-4-module-policy-4.8.0-2  |
|  datacenter-gpu-manager-4-module-sysmon-4.8.0-2  |
|  datacenter-gpu-manager-4-multinode-4.8.0-2  |
|  datacenter-gpu-manager-4-multinode-cuda12-4.8.0-2  |
|  datacenter-gpu-manager-4-multinode-cuda13-4.8.0-2  |
|  datacenter-gpu-manager-4-proprietary-4.8.0-2  |
|  datacenter-gpu-manager-4-proprietary-cuda11-4.8.0-2  |
|  datacenter-gpu-manager-4-proprietary-cuda12-4.8.0-2  |
|  datacenter-gpu-manager-4-proprietary-cuda13-4.8.0-2  |
|  datacenter-gpu-manager-4-python3-4.8.0-2  |
|  dcgmi-4.8.0-2  |
|  egl-wayland-1.1.24-1.amzn2023  |
|  egl-wayland-devel-1.1.24-1.amzn2023  |
|  libcublas13-cuda-13-13.10.1.6-1  |
|  libcublas13-devel-cuda-13-13.10.1.6-1  |
|  libdcgm-4.8.0-2  |
|  libnccl-2.32.7-1\+cuda13.5  |
|  libnccl-devel-2.32.7-1\+cuda13.5  |
|  libnccl-static-2.32.7-1\+cuda13.5  |
|  libnvidia-container-devel-1.20.2-1  |
|  libnvidia-container-static-1.20.2-1  |
|  libnvidia-container-tools-1.20.2-1  |
|  libnvidia-container1-1.20.2-1  |
|  libnvimgcodec0-cuda-12-0.10.1.12-1  |
|  libnvimgcodec0-cuda-13-0.10.1.12-1  |
|  libnvimgcodec0-devel-cuda-12-0.10.1.12-1  |
|  libnvimgcodec0-devel-cuda-13-0.10.1.12-1  |
|  libnvimgcodec0-static-cuda-12-0.10.1.12-1  |
|  libnvimgcodec0-static-cuda-13-0.10.1.12-1  |
|  nv-hostengine-4.8.0-2  |
|  nvidia-container-toolkit-1.20.2-1  |
|  nvidia-container-toolkit-base-1.20.2-1  |
|  nvimgcodec-0.10.1-1  |
|  nvimgcodec-cuda-12-0.10.1.12-1  |
|  nvimgcodec-cuda-13-0.10.1.12-1  |
|  nvimgcodec0-0.10.1-1  |

## Image Updates
<a name="ami-updates-2023.12.20261204"></a>

### Default Kernel 6.18 AMI
<a name="amis-2023.12.20261204.Default-Kernel-6-18-AMI"></a>

This section provides details about new/updated packages in Default Kernel 6.18 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-hibinit-agent-1.0.13-0.amzn2023  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-debuginfod-client-0.188-3.amzn2023.0.5  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-gconv-extra-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel6.18-tools-1:6.18.65-130.183.amzn2023  |
|  kernel6.18-1:6.18.65-130.183.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  nspr-4.39.0-7.amzn2023.0.1  |
|  nss-softokn-freebl-3.124.0-7.amzn2023.0.1  |
|  nss-softokn-3.124.0-7.amzn2023.0.1  |
|  nss-sysinit-3.124.0-7.amzn2023.0.1  |
|  nss-util-3.124.0-7.amzn2023.0.1  |
|  nss-3.124.0-7.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  perl-IO-Socket-SSL-2.075-1.amzn2023.0.4  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  rust-toolset-srpm-macros-1.100.0-1.amzn2023  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Minimal Kernel 6.18 AMI
<a name="amis-2023.12.20261204.Minimal-Kernel-6-18-AMI"></a>

This section provides details about new/updated packages in Minimal Kernel 6.18 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel6.18-1:6.18.65-130.183.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Default Kernel 6.12 AMI
<a name="amis-2023.12.20261204.Default-Kernel-6-12-AMI"></a>

This section provides details about new/updated packages in Default Kernel 6.12 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-hibinit-agent-1.0.13-0.amzn2023  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-debuginfod-client-0.188-3.amzn2023.0.5  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-gconv-extra-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel6.12-tools-1:6.12.116-143.222.amzn2023  |
|  kernel6.12-1:6.12.116-143.222.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  nspr-4.39.0-7.amzn2023.0.1  |
|  nss-softokn-freebl-3.124.0-7.amzn2023.0.1  |
|  nss-softokn-3.124.0-7.amzn2023.0.1  |
|  nss-sysinit-3.124.0-7.amzn2023.0.1  |
|  nss-util-3.124.0-7.amzn2023.0.1  |
|  nss-3.124.0-7.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  perl-IO-Socket-SSL-2.075-1.amzn2023.0.4  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  rust-toolset-srpm-macros-1.100.0-1.amzn2023  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Minimal Kernel 6.12 AMI
<a name="amis-2023.12.20261204.Minimal-Kernel-6-12-AMI"></a>

This section provides details about new/updated packages in Minimal Kernel 6.12 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel6.12-1:6.12.116-143.222.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Default Kernel 6.1 AMI
<a name="amis-2023.12.20261204.Default-Kernel-6-1-AMI"></a>

This section provides details about new/updated packages in Default Kernel 6.1 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-hibinit-agent-1.0.13-0.amzn2023  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-debuginfod-client-0.188-3.amzn2023.0.5  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-gconv-extra-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel-tools-1:6.1.192-240.417.amzn2023  |
|  kernel-1:6.1.192-240.417.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  nspr-4.39.0-7.amzn2023.0.1  |
|  nss-softokn-freebl-3.124.0-7.amzn2023.0.1  |
|  nss-softokn-3.124.0-7.amzn2023.0.1  |
|  nss-sysinit-3.124.0-7.amzn2023.0.1  |
|  nss-util-3.124.0-7.amzn2023.0.1  |
|  nss-3.124.0-7.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  perl-IO-Socket-SSL-2.075-1.amzn2023.0.4  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  rust-toolset-srpm-macros-1.100.0-1.amzn2023  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Minimal Kernel 6.1 AMI
<a name="amis-2023.12.20261204.Minimal-Kernel-6-1-AMI"></a>

This section provides details about new/updated packages in Minimal Kernel 6.1 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2023.12.20261204-0.amzn2023  |
|  dbus-common-1:1.12.28-1.amzn2023.0.2  |
|  dbus-libs-1:1.12.28-1.amzn2023.0.2  |
|  dbus-1:1.12.28-1.amzn2023.0.2  |
|  ec2-utils-2.3.0-1.amzn2023.0.2  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-all-langpacks-2.34-231.amzn2023.0.7  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-locale-source-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  grub2-common-1:2.06-61.amzn2023.0.25  |
|  grub2-efi-x64-ec2-1:2.06-61.amzn2023.0.25  |
|  grub2-pc-modules-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-minimal-1:2.06-61.amzn2023.0.25  |
|  grub2-tools-1:2.06-61.amzn2023.0.25  |
|  kernel-livepatch-repo-s3-2023.12.20261204-0.amzn2023  |
|  kernel-1:6.1.192-240.417.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libseccomp-2.5.3-1.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  openssl-1:3.5.8-1.amzn2023.0.5  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |
|  zstd-1.5.7-2.amzn2023.0.1  |

### Default Container
<a name="amis-2023.12.20261204.Default-Container"></a>

This section provides details about new/updated packages in Default Container.

| Package |
| --- |
|  amazon-linux-repo-cdn-2023.12.20261204-0.amzn2023  |
|  elfutils-default-yama-scope-0.188-3.amzn2023.0.5  |
|  elfutils-libelf-0.188-3.amzn2023.0.5  |
|  elfutils-libs-0.188-3.amzn2023.0.5  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-minimal-langpack-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  python3-gpg-1.23.2-183.amzn2023  |
|  python3-libs-3.9.25-1.amzn2023.0.12  |
|  python3-3.9.25-1.amzn2023.0.12  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |

### Minimal Container
<a name="amis-2023.12.20261204.Minimal-Container"></a>

This section provides details about new/updated packages in Minimal Container.

| Package |
| --- |
|  amazon-linux-repo-cdn-2023.12.20261204-0.amzn2023  |
|  glibc-common-2.34-231.amzn2023.0.7  |
|  glibc-minimal-langpack-2.34-231.amzn2023.0.7  |
|  glibc-2.34-231.amzn2023.0.7  |
|  gpgme-1.23.2-183.amzn2023  |
|  krb5-libs-1.21.3-8.amzn2023.0.3  |
|  libzstd-1.5.7-2.amzn2023.0.1  |
|  openssl-fips-provider-latest-1:3.5.8-1.amzn2023.0.5  |
|  openssl-libs-1:3.5.8-1.amzn2023.0.5  |
|  sqlite-libs-3.40.0-1.amzn2023.0.10  |
|  system-release-2023.12.20261204-0.amzn2023  |

## Contact us
<a name="amis-2023.12.20261204.contact-us"></a>

If you find a security issue, see [the Amazon Linux security policy on GitHub](https://github.com/amazonlinux/amazon-linux-2023/security/policy) instead of opening a GitHub issue.

We use GitHub issues to gather feedback about AL2023 and to track bug reports and feature requests. You can look at [existing issues on GitHub](https://github.com/amazonlinux/amazon-linux-2023/issues) to see whether your concern is already known. If it is not, open a [new issue on GitHub](https://github.com/amazonlinux/amazon-linux-2023/issues/new/choose).

If you only have questions about AL2023, feel free to start or join a [discussion on GitHub](https://github.com/amazonlinux/amazon-linux-2023/discussions). Feedback on AL2023 can also be provided through your designated AWS representative.
