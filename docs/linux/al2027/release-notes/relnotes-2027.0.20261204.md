---
source_url: https://docs.aws.amazon.com/linux/al2027/release-notes/relnotes-2027.0.20261204.html
---

# Amazon Linux 2027 (AL2027) preview version 2027.0.20261204 release notes

These are the release notes for Amazon Linux 2027 (AL2027) preview version 2027.0.20261204.

**Contents**
+ [Release summary](#release-summary-2027.0.20261204)
+ [Repository Updates](#repository-updates-2027.0.20261204)
  + [Core New Packages](#amis-2027.0.20261204.Core-New-Packages)
  + [Core Updated Packages](#amis-2027.0.20261204.Core-Updated-Packages)
+ [Image Updates](#ami-updates-2027.0.20261204)
  + [Default Kernel 7.3 AMI](#amis-2027.0.20261204.Default-Kernel-7-3-AMI)
  + [Minimal Kernel 7.3 AMI](#amis-2027.0.20261204.Minimal-Kernel-7-3-AMI)
  + [Default Container](#amis-2027.0.20261204.Default-Container)
  + [Minimal Container](#amis-2027.0.20261204.Minimal-Container)
+ [Contact us](#amis-2027.0.20261204.contact-us)

**AL2027 Preview**
 AL2027 is currently available for preview, for more information see the [ AL2027 User Guide](https://docs.aws.amazon.com/linux/al2027/ug/what-is.html). It is intended for evaluation and testing only and is not recommended for production workloads.

## Release summary
<a name="release-summary-2027.0.20261204"></a>

This release is an update to the AL2027 preview.

**Notable updates**
+ The AL2027 preview now ships Linux kernel version 7.3, with the base package named `kernel7.3` (`kernel7.3-7.3.5-21.167.amzn2027`).
+ `elfutils` has been updated to `0.195-1.amzn2027.0.2`. `eu-ar` no longer silently sets owner UIDs and GIDs larger than `999999` to `0`, a workaround included in earlier AL2027 `elfutils` builds. `eu-ar` now matches upstream `elfutils`: `eu-ar -r` fails with `cannot represent ar_uid` (or `cannot represent ar_gid`) when a member's owner ID doesn't fit in the 6-digit `ar` header field. To archive such files, use deterministic mode (`eu-ar -rD`).
+ `mercurial` has been updated to version `7.2.6`. TAR and ZIP archives created with `hg archive` now include explicit entries for parent directories, and symbolic links are written last. Archive entry order and checksums might change, so review any automation that compares them.

**Security updates**
+ For information on the CVEs addressed in this release, see the [Amazon Linux Security Center (ALAS)](https://alas.aws.amazon.com/alas2027.html).
+ For visibility into the status of CVEs that haven't been addressed yet, see the [Amazon Linux Security Center CVE Explorer](https://explore.alas.aws.amazon.com/).

## Repository Updates
<a name="repository-updates-2027.0.20261204"></a>

### Core New Packages
<a name="amis-2027.0.20261204.Core-New-Packages"></a>

This section provides details about Core New Packages.

| Package |
| --- |
|  codex-0.170.0-1.amzn2027  |
|  kernel7.3-7.3.5-21.167.amzn2027  |
|  nodejs26-26.14.0-1.amzn2027.0.1  |
|  ruby4.0-4.0.10-41.amzn2027.0.1  |

### Core Updated Packages
<a name="amis-2027.0.20261204.Core-Updated-Packages"></a>

This section provides details about Core Updated Packages.

| Package |
| --- |
|  7zip-26.06-1.amzn2027  |
|  Cython-3.2.8-2.amzn2027  |
|  ImageMagick-7.1.2.36-1.amzn2027.0.1  |
|  PyYAML-6.0.3-3.amzn2027  |
|  accountsservice-26.27.3-1.amzn2027  |
|  adcli-0.9.1-10.amzn2027.0.4  |
|  adwaita-fonts-51.0-1.amzn2027  |
|  adwaita-icon-theme-51.0-1.amzn2027  |
|  alsa-lib-1.2.16.1-1.amzn2027.0.1  |
|  ansible-core-2.21.6-1.amzn2027.0.1  |
|  apr-1.7.6-5.amzn2027.0.4  |
|  at-spi2-core-2.62.1-1.amzn2027  |
|  audit-4.1.3-1.amzn2027.0.4  |
|  aws-nitro-tpm-tools-2.0.0-1.amzn2027  |
|  awscli-2-2.36.47-1.amzn2027.0.5  |
|  babel-2.18.0-2.amzn2027  |
|  blueprint-compiler-0.22.2-1.amzn2027  |
|  btrfs-progs-7.1-1.amzn2027.0.3  |
|  byteman-4.0.28-1.amzn2027.0.1  |
|  clamav1.4-1.4.7-1.amzn2027.0.1  |
|  clamav1.5-1.5.5-1.amzn2027.0.1  |
|  composer-2.11.3-1.amzn2027  |
|  crash-9.0.3-1.amzn2027.0.2  |
|  createrepo\_c-1.2.1-4.amzn2027.0.8  |
|  dav1d-1.5.4-1.amzn2027  |
|  dblatex-0.3.12-2.amzn2027  |
|  dbus-1.16.4-1.amzn2027  |
|  dconf-51.0-1.amzn2027  |
|  device-mapper-multipath-0.13.1-1.amzn2027.0.1  |
|  device-mapper-persistent-data-1.3.3-1.amzn2027.0.3  |
|  dnf5-5.4.2.1-38.amzn2027.0.4  |
|  dotnet10.0-10.0.115-1.amzn2027.0.1  |
|  dtc-1.8.1-5.amzn2027.0.4  |
|  ec2-hibinit-agent-1.0.13-0.amzn2027  |
|  ec2-utils-2.2.0-1.amzn2027.0.6  |
|  edk2-20260508-19.amzn2027.0.1  |
|  elfutils-0.195-1.amzn2027.0.2  |
|  ephemeral-port-reserve-1.1.4-16.amzn2027.0.3  |
|  evolution-data-server-3.62.1-1.amzn2027  |
|  exiv2-0.28.6-2.amzn2027  |
|  firefox-153.8.0-1.amzn2027.0.2  |
|  firewalld-2.4.0-2.amzn2027.0.3  |
|  flexiblas-3.5.0-3.amzn2027.0.3  |
|  fontforge-20251009-3.amzn2027.0.3  |
|  fonttools-4.62.1-1.amzn2027.0.4  |
|  freeradius-3.2.8-3.amzn2027.0.3  |
|  freerdp-3.33.1-1.amzn2027  |
|  gcr-4.4.1-1.amzn2027  |
|  gdb-17.1-5.amzn2027.0.6  |
|  gdk-pixbuf2-2.44.8-1.amzn2027  |
|  gdm-51.0-3.amzn2027  |
|  git-2.55.0-1.amzn2027.0.6  |
|  gjs-1.90.1-1.amzn2027  |
|  gl-manpages-1.1-22.20190306.amzn2027.0.5  |
|  glib-networking-2.90.0-1.amzn2027.0.2  |
|  glib2-2.90.1-1.amzn2027  |
|  glibmm2.4-2.66.10-1.amzn2027  |
|  glibmm2.68-2.90.0-1.amzn2027  |
|  glycin-2.2.1-1.amzn2027  |
|  gnome-backgrounds-51.0.1-1.amzn2027  |
|  gnome-calculator-51.1-1.amzn2027  |
|  gnome-control-center-51.0-1.amzn2027  |
|  gnome-desktop3-51.0-1.amzn2027.0.2  |
|  gnome-extensions-app-51\~alpha-1.amzn2027  |
|  gnome-keyring-51.1-1.amzn2027  |
|  gnome-remote-desktop-51.0-1.amzn2027  |
|  gnome-session-51.0-1.amzn2027  |
|  gnome-settings-daemon-51.0-1.amzn2027  |
|  gnome-shell-51.0-1.amzn2027.0.1  |
|  gnome-shell-extensions-51.0-1.amzn2027  |
|  gnome-system-monitor-51.1-1.amzn2027  |
|  gnome-text-editor-51.0-1.amzn2027  |
|  gnulib-0-60.20260801git9748dc4.amzn2027.0.3  |
|  google-guice-5.1.0-2.amzn2027.0.6  |
|  gpgme-2.0.1-5.amzn2027.0.3  |
|  graphviz-14.1.4-2.amzn2027.0.8  |
|  grub2-2.12-58.amzn2027.0.8  |
|  gsettings-desktop-schemas-51.0-1.amzn2027  |
|  gstreamer1-1.28.8-1.amzn2027.0.1  |
|  gstreamer1-plugins-bad-free-1.28.8-1.amzn2027  |
|  gstreamer1-plugins-base-1.28.8-1.amzn2027.0.2  |
|  gstreamer1-plugins-good-1.28.8-1.amzn2027.0.3  |
|  gtk4-4.24.1-1.amzn2027  |
|  gtkmm4.0-4.24.0-1.amzn2027  |
|  gtksourceview5-5.22.0-1.amzn2027  |
|  gvfs-1.62.0-1.amzn2027  |
|  haproxy-3.4.9-1.amzn2027.0.1  |
|  hunspell-en-0.20260225-2.amzn2027.0.6  |
|  icu-77.1-2.amzn2027.0.4  |
|  iso-codes-4.20.1-3.amzn2027.0.6  |
|  jsoncpp-1.9.4-3.amzn2027.0.5  |
|  lasso-2.9.0-3.amzn2027.0.3  |
|  ldns-1.9.0-2.amzn2027.0.3  |
|  libadwaita-1.10.0-1.amzn2027  |
|  libcloudproviders-0.4.1-1.amzn2027.0.1  |
|  libcomps-0.1.24-1.amzn2027.0.3  |
|  libde265-1.0.18-2.amzn2027.0.1  |
|  libdex-1.2.0-1.amzn2027  |
|  libevdev-1.13.3-1.amzn2027.0.4  |
|  libevent-2.1.12-16.amzn2027.0.7  |
|  libgexiv2-0.16.2-1.amzn2027  |
|  libglvnd-1.7.0-9.amzn2027.0.10  |
|  libnbd-1.25.5-1.amzn2027.0.3  |
|  libnfs-6.0.2-6.amzn2027.0.3  |
|  libnvme-1.16.1-1.amzn2027.0.3  |
|  libpfm-4.13.0-20.amzn2027.0.3  |
|  libpng-1.6.58-1.amzn2027.0.2  |
|  libpsl-0.21.5-1.amzn2027.0.4  |
|  libreswan-5.4.2-1.amzn2027  |
|  librsvg2-2.63.2-1.amzn2027  |
|  libsecret-0.21.8.2-1.amzn2027  |
|  libselinux-3.10-1.amzn2027.0.3  |
|  libsemanage-3.10-1.amzn2027.0.3  |
|  libsndfile-1.2.2-12.amzn2027.0.4  |
|  libstoragemgmt-1.10.3-1.amzn2027.0.4  |
|  libtevent-0.17.1-3.amzn2027.0.4  |
|  libuser-0.64-16.amzn2027.0.3  |
|  libva-2.24.1-2.amzn2027.0.1  |
|  libvirt-12.0.0-3.amzn2027.0.7  |
|  libvirt-python-12.0.0-1.amzn2027.0.6  |
|  libvpx-1.17.0-1.amzn2027  |
|  libxslt-1.1.43-1.amzn2027.0.6  |
|  localsearch-3.12.0-1.amzn2027  |
|  loupe-51.0-1.amzn2027  |
|  lshw-B.02.20-10.amzn2027.0.4  |
|  lttng-ust-2.14.0-4.amzn2027.0.3  |
|  lustre-client-2.15.6-37.amzn2027  |
|  makedumpfile-1.8.0-1.amzn2027  |
|  mariadb1011-10.11.20-1.amzn2027.0.1  |
|  mariadb114-11.4.14-1.amzn2027.0.1  |
|  mariadb118-11.8.10-1.amzn2027.0.1  |
|  mariadb123-12.3.4-1.amzn2027.0.1  |
|  maturin-1.9.6-2.amzn2027  |
|  mercurial-7.2.6-1.amzn2027.0.1  |
|  mesa-26.1.5-1.amzn2027.0.5  |
|  meson-1.11.1-2.amzn2027  |
|  mod\_perl-2.0.14-1.amzn2027.0.1  |
|  mod\_security\_crs-4.15.0-4.amzn2027.0.1  |
|  mpg123-1.33.6-1.amzn2027  |
|  mutter-51.0-1.amzn2027  |
|  nautilus-51.1-1.amzn2027  |
|  net-snmp-5.9.4-18.amzn2027.0.3  |
|  netpbm-11.13.00-2.amzn2027.0.5  |
|  newt-0.52.25-5.amzn2027.0.3  |
|  nftables-1.1.3-6.amzn2027.0.4  |
|  nghttp2-1.68.0-3.amzn2027.0.6  |
|  nginx-1.30.8-1.amzn2027.0.1  |
|  nginx-awslc-1.30.8-1.amzn2027.0.1  |
|  nginx-mod-headers-more-0.39-1.amzn2027.0.13  |
|  nginx-mod-njs-1.0.2-1.amzn2027.0.3  |
|  nodejs24-24.23.0-1.amzn2027.0.1  |
|  nototools-0.2.20-4.amzn2027.0.3  |
|  nss-3.124.0-7.amzn2027  |
|  nv-codec-headers-13.1.15.0-1.amzn2027.0.1  |
|  nvme-cli-2.16-2.amzn2027.0.1  |
|  objectweb-asm-9.11.1-1.amzn2027.0.1  |
|  open-vmdk-0.3.12-1.amzn2027.0.4  |
|  openexr-3.2.4-7.amzn2027.0.4  |
|  openssl-3.5.8-5.amzn2027  |
|  osinfo-db-tools-1.12.0-1.amzn2027.0.4  |
|  pacemaker-3.0.2-0.3.amzn2027.0.4  |
|  pam\_wrapper-1.1.8-1.amzn2027.0.3  |
|  pango-1.58.2-1.amzn2027  |
|  pangomm2.48-2.58.0-1.amzn2027  |
|  papers-51.0-3.amzn2027  |
|  parted-3.6-13.amzn2027.0.4  |
|  pcs-0.12.2-1.amzn2027.0.6  |
|  perl-Convert-ASN1-0.37-1.amzn2027  |
|  perl-Data-Dump-Streamer-3.002-1.amzn2027.0.1  |
|  perl-IO-Socket-SSL-2.098-2.amzn2027.0.1  |
|  perl-JSON-XS-4.06-1.amzn2027  |
|  perl-Net-DNS-1.58-1.amzn2027.0.1  |
|  pesign-116-9.amzn2027.0.4  |
|  pipewire-1.6.9-1.amzn2027.0.2  |
|  policycoreutils-3.10-4.amzn2027.0.5  |
|  pyOpenSSL-26.4.0-3.amzn2027  |
|  pyelftools-0.33-3.amzn2027  |
|  pygobject3-3.58.1-1.amzn2027.0.2  |
|  pyparsing-3.1.2-2.amzn2027  |
|  pyparted-3.13.0-8.amzn2027.0.4  |
|  pytest-9.0.3-2.amzn2027  |
|  python-Pallets-Sphinx-Themes-2.5.0-2.amzn2027  |
|  python-absl-py-2.4.0-2.amzn2027  |
|  python-annotated-doc-0.0.5-2.amzn2027  |
|  python-appdirs-1.4.4-3.amzn2027  |
|  python-argcomplete-3.6.3-1.amzn2027.0.4  |
|  python-atomicwrites-1.4.0-6.amzn2027.0.3  |
|  python-attrs-26.1.0-2.amzn2027  |
|  python-bcrypt-4.3.0-2.amzn2027  |
|  python-breathe-4.36.0-3.amzn2027  |
|  python-cachetools-7.1.6-2.amzn2027  |
|  python-certifi-2026.01.04-3.amzn2027  |
|  python-cffi-2.0.0-2.amzn2027  |
|  python-chardet-6.0.0.post1-2.amzn2027  |
|  python-charset-normalizer-3.4.9-2.amzn2027  |
|  python-click-8.4.2-2.amzn2027  |
|  python-cloudpickle-3.1.2-3.amzn2027  |
|  python-colorama-0.4.6-3.amzn2027  |
|  python-configargparse-1.7.5-2.amzn2027  |
|  python-configshell-2.0.2-4.amzn2027.0.4  |
|  python-crypt-r-3.13.1-3.amzn2027  |
|  python-cups-2.0.4-11.amzn2027.0.3  |
|  python-daemon-3.1.0-3.amzn2027  |
|  python-dateutil-2.9.0.post0-2.amzn2027  |
|  python-decorator-5.3.0-3.amzn2027  |
|  python-defusedxml-0.7.1-3.amzn2027  |
|  python-deprecated-1.3.1-5.amzn2027.0.4  |
|  python-dill-0.4.1-3.amzn2027  |
|  python-docopt-ng-0.9.0-2.amzn2027  |
|  python-docs-theme-2026.4-2.amzn2027  |
|  python-docutils-0.21.2-3.amzn2027  |
|  python-editables-0.6-2.amzn2027  |
|  python-elementpath-4.8.0-3.amzn2027  |
|  python-filelock-3.20.3-2.amzn2027  |
|  python-fixtures-4.3.2-2.amzn2027  |
|  python-flaky-3.8.1-3.amzn2027  |
|  python-flask-3.1.3-1.amzn2027.0.5  |
|  python-flit-3.12.0-2.amzn2027  |
|  python-freezegun-1.5.5-2.amzn2027  |
|  python-fs-2.4.16-18.amzn2027.0.5  |
|  python-google-crc32c-1.8.0-2.amzn2027  |
|  python-hatchling-1.31.0-2.amzn2027  |
|  python-httpbin-0.10.4-1.amzn2027.0.5  |
|  python-hyperlink-21.0.0-2.amzn2027  |
|  python-idna-3.11-3.amzn2027  |
|  python-impacket-0.13.1-2.amzn2027  |
|  python-incremental-24.7.2-3.amzn2027  |
|  python-iniconfig-2.3.0-2.amzn2027  |
|  python-lark-1.2.2-3.amzn2027  |
|  python-markdown-3.11.4-1.amzn2027  |
|  python-markdown-it-py-4.2.0-2.amzn2027  |
|  python-markupsafe-3.0.2-3.amzn2027  |
|  python-mimeparse-2.0.0-3.amzn2027  |
|  python-mock-4.0.3-2.amzn2027  |
|  python-more-itertools-10.8.0-2.amzn2027  |
|  python-munkres-1.1.4-3.amzn2027  |
|  python-packaging-26.3-2.amzn2027  |
|  python-parso-0.8.7-2.amzn2027  |
|  python-pathspec-1.1.1-2.amzn2027  |
|  python-pdm-backend-2.4.5-2.amzn2027  |
|  python-pefile-2024.8.26-3.amzn2027  |
|  python-pkgconfig-1.6.0-3.amzn2027  |
|  python-platformdirs-4.9.1-2.amzn2027  |
|  python-poetry-core-2.4.1-2.amzn2027  |
|  python-pretend-1.0.9-3.amzn2027  |
|  python-prettytable-3.10.0-3.amzn2027  |
|  python-process-tests-3.0.0-3.amzn2027  |
|  python-progressbar2-4.5.0-2.amzn2027  |
|  python-prompt-toolkit-3.0.52-2.amzn2027  |
|  python-psutil-7.2.2-3.amzn2027  |
|  python-psycopg2-2.9.12-3.amzn2027.0.2  |
|  python-pybeam-0.8.1-2.amzn2027  |
|  python-pycparser-3.00-2.amzn2027  |
|  python-pygments-2.20.0-2.amzn2027  |
|  python-pygments-pytest-2.4.0-3.amzn2027  |
|  python-pyproject-api-1.9.1-3.amzn2027  |
|  python-pyroute2-0.9.6-2.amzn2027  |
|  python-pyrsistent-0.20.0-2.amzn2027  |
|  python-pytest-asyncio-1.4.0-2.amzn2027  |
|  python-pytest-env-0.6.2^20170617gitafb13a0-2.amzn2027  |
|  python-pytest-expect-1.1.0-1.amzn2027.0.5  |
|  python-pytest-github-actions-annotate-failures-0.2.0-3.amzn2027  |
|  python-pytest-lazy-fixtures-1.1.4-3.amzn2027  |
|  python-pytest-randomly-4.1.0-2.amzn2027  |
|  python-pytest-subtests-0.15.0-2.amzn2027  |
|  python-pyudev-0.24.4-3.amzn2027  |
|  python-qrcode-8.0-3.amzn2027  |
|  python-railroad-diagrams-3.0.1-2.amzn2027  |
|  python-referencing-0.37.0-2.amzn2027  |
|  python-requests-unixsocket-0.4.1-3.amzn2027  |
|  python-rpds-py-0.30.0-2.amzn2027  |
|  python-ruamel-yaml-clib-0.2.15-2.amzn2027  |
|  python-scikit-build-core-0.11.5-2.amzn2027  |
|  python-semantic\_version-2.10.0-2.amzn2027  |
|  python-setproctitle-1.3.7-3.amzn2027  |
|  python-setuptools-84.0.0-1.amzn2027.0.6  |
|  python-shellingham-1.5.4-2.amzn2027  |
|  python-six-1.17.0-3.amzn2027  |
|  python-sphinx-8.2.3-2.amzn2027  |
|  python-sphinx-issues-6.0.0-3.amzn2027  |
|  python-sphinx-notfound-page-1.0.4-6.amzn2027.0.3  |
|  python-sphinx-removed-in-0.2.3-3.amzn2027  |
|  python-sphinx-theme-alabaster-0.7.16-9.amzn2027  |
|  python-sphinx\_rtd\_theme-3.1.0-2.amzn2027  |
|  python-sphinxcontrib-apidoc-0.6.0-3.amzn2027  |
|  python-sphinxcontrib-devhelp-2.0.0-3.amzn2027  |
|  python-sphinxcontrib-qthelp-2.0.0-3.amzn2027  |
|  python-sphinxcontrib-serializinghtml-2.0.0-3.amzn2027  |
|  python-systemd-235-2.amzn2027  |
|  python-testpath-0.6.0-3.amzn2027  |
|  python-testscenarios-0.6.1-3.amzn2027  |
|  python-testtools-2.8.7-3.amzn2027  |
|  python-time-machine-2.16.0-2.amzn2027  |
|  python-toml-0.10.2-3.amzn2027  |
|  python-tomli-w-1.2.0-3.amzn2027  |
|  python-tornado-6.6.1-2.amzn2027  |
|  python-tox-current-env-0.0.17-2.amzn2027  |
|  python-trove-classifiers-2026.6.1.19-2.amzn2027  |
|  python-types-pyyaml-6.0.1-3.amzn2027  |
|  python-waitress-3.0.2-3.amzn2027  |
|  python-watchdog-6.0.0-2.amzn2027  |
|  python-wcwidth-0.7.0-2.amzn2027  |
|  python-websockets-15.0.1-2.amzn2027  |
|  python-werkzeug-3.1.8-2.amzn2027  |
|  python-wrapt-2.2.2-1.amzn2027.0.4  |
|  python-xmlschema-3.4.5-3.amzn2027  |
|  python-zope-event-6.0-2.amzn2027.0.4  |
|  python-zope-interface-8.5-1.amzn2027.0.5  |
|  python-zope-testing-6.2-2.amzn2027  |
|  python3-docs-3.15.0\~b4-2.amzn2027  |
|  python3.14-3.14.10-1.amzn2027.0.4  |
|  python3.15-3.15.2-1.amzn2027.0.3  |
|  pyxattr-0.7.2-19.amzn2027.0.5  |
|  qemu-11.0.4-4.amzn2027  |
|  re2c-3.1-1.amzn2027.0.4  |
|  realmd-0.17.1-19.amzn2027.0.7  |
|  rpmlint-2.8.0-4.amzn2027.0.3  |
|  rrdtool-1.9.0-11.amzn2027.0.4  |
|  rsync-3.5.2-1.amzn2027.0.2  |
|  rsyslog-8.2608.0-3.amzn2027  |
|  rust-1.100.0-1.amzn2027  |
|  rust-cargo-c-0.10.28-1.amzn2027  |
|  sanlock-4.2.0-1.amzn2027.0.3  |
|  satyr-0.43-11.amzn2027.0.3  |
|  sbc-2.1-2.amzn2027  |
|  selinux-policy-45.23-5.amzn2027  |
|  setools-4.6.0-5.amzn2027.0.3  |
|  shaderc-2026.1-1.amzn2027.0.5  |
|  shadow-utils-4.19.0-7.amzn2027.0.10  |
|  sisu-1.0.0-1.amzn2027.0.1  |
|  speex-1.2.0-20.amzn2027.0.2  |
|  spirv-tools-2026.1-2.amzn2027.0.5  |
|  sqlite-3.54.1-1.amzn2027.0.2  |
|  subversion-1.14.5-3.amzn2027.0.6  |
|  sudo-1.9.17-1.p2.amzn2027.0.7  |
|  suitesparse-7.11.0-1.amzn2027.0.1  |
|  swig-4.4.1-4.amzn2027.0.4  |
|  system-release-2027.0.20261204-0.amzn2027  |
|  systemtap-5.6-1.amzn2027.0.4  |
|  tbb-2022.3.0-1.amzn2027.0.3  |
|  tecla-51.0-1.amzn2027.0.1  |
|  tinysparql-3.12.0-1.amzn2027  |
|  tomcat-native-2.0.17-1.amzn2027.0.1  |
|  tomcat10-10.1.62-1.amzn2027.0.1  |
|  tomcat9-9.0.124-1.amzn2027.0.1  |
|  tuna-0.20-4.amzn2027.0.3  |
|  tuned-2.27.0-1.amzn2027.0.2  |
|  valkey-9.0.8-1.amzn2027.0.1  |
|  volume\_key-0.3.12-30.amzn2027.0.4  |
|  vsftpd-3.0.5-14.amzn2027.0.1  |
|  vte291-0.84.1-1.amzn2027  |
|  vulkan-loader-1.4.341.0-1.amzn2027.0.5  |
|  vulkan-tools-1.4.341.0-1.amzn2027.0.5  |
|  vulkan-utility-libraries-1.4.341.0-1.amzn2027.0.5  |
|  vulkan-validation-layers-1.4.341.0-2.amzn2027.0.5  |
|  wget1-1.25.0-5.amzn2027.0.3  |
|  wireplumber-0.5.18-1.amzn2027  |
|  wireshark-4.6.10-1.amzn2027.0.1  |
|  xdg-desktop-portal-gnome-51.0-1.amzn2027  |
|  yasm-1.3.0^20250625git121ab15-5.amzn2027.0.7  |
|  zstd-1.5.7-2.amzn2027.0.2  |

## Image Updates
<a name="ami-updates-2027.0.20261204"></a>

### Default Kernel 7.3 AMI
<a name="amis-2027.0.20261204.Default-Kernel-7-3-AMI"></a>

This section provides details about new/updated packages in Default Kernel 7.3 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2027.0.20261204-0.amzn2027  |
|  audit-libs-4.1.3-1.amzn2027.0.4  |
|  audit-rules-4.1.3-1.amzn2027.0.4  |
|  audit-4.1.3-1.amzn2027.0.4  |
|  awscli-2-2.36.47-1.amzn2027.0.5  |
|  compact-dnf-utils-5.4.2.1-38.amzn2027.0.4  |
|  dbus-common-1:1.16.4-1.amzn2027  |
|  dbus-libs-1:1.16.4-1.amzn2027  |
|  dbus-1:1.16.4-1.amzn2027  |
|  dnf5-plugins-5.4.2.1-38.amzn2027.0.4  |
|  dnf5-5.4.2.1-38.amzn2027.0.4  |
|  ec2-utils-2.2.0-1.amzn2027.0.6  |
|  elfutils-libelf-0.195-1.amzn2027.0.2  |
|  elfutils-libs-0.195-1.amzn2027.0.2  |
|  glib2-2.90.1-1.amzn2027  |
|  grub2-common-1:2.12-58.amzn2027.0.8  |
|  grub2-efi-x64-ec2-1:2.12-58.amzn2027.0.8  |
|  grub2-pc-modules-1:2.12-58.amzn2027.0.8  |
|  grub2-tools-minimal-1:2.12-58.amzn2027.0.8  |
|  grub2-tools-1:2.12-58.amzn2027.0.8  |
|  kernel7.3-tools-7.3.5-21.167.amzn2027  |
|  kernel7.3-7.3.5-21.167.amzn2027  |
|  libdnf5-cli-5.4.2.1-38.amzn2027.0.4  |
|  libdnf5-5.4.2.1-38.amzn2027.0.4  |
|  libevent-2.1.12-16.amzn2027.0.7  |
|  libicu-77.1-2.amzn2027.0.4  |
|  libnghttp2-1.68.0-3.amzn2027.0.6  |
|  libpsl-0.21.5-1.amzn2027.0.4  |
|  libselinux-utils-3.10-1.amzn2027.0.3  |
|  libselinux-3.10-1.amzn2027.0.3  |
|  libsemanage-3.10-1.amzn2027.0.3  |
|  libtevent-0.17.1-3.amzn2027.0.4  |
|  libzstd-1.5.7-2.amzn2027.0.2  |
|  openssl-fips-provider-latest-1:3.5.8-5.amzn2027  |
|  openssl-libs-1:3.5.8-5.amzn2027  |
|  openssl-1:3.5.8-5.amzn2027  |
|  policycoreutils-python-utils-3.10-4.amzn2027.0.5  |
|  policycoreutils-3.10-4.amzn2027.0.5  |
|  python3-attrs-26.1.0-2.amzn2027  |
|  python3-audit-4.1.3-1.amzn2027.0.4  |
|  python3-certifi-2026.01.04-3.amzn2027  |
|  python3-charset-normalizer-3.4.9-2.amzn2027  |
|  python3-colorama-0.4.6-3.amzn2027  |
|  python3-daemon-3.1.0-3.amzn2027  |
|  python3-dateutil-1:2.9.0.post0-2.amzn2027  |
|  python3-docutils-0.21.2-3.amzn2027  |
|  python3-idna-3.11-3.amzn2027  |
|  python3-libs-3.15.2-1.amzn2027.0.3  |
|  python3-libselinux-3.10-1.amzn2027.0.3  |
|  python3-libsemanage-3.10-1.amzn2027.0.3  |
|  python3-markupsafe-3.0.2-3.amzn2027  |
|  python3-policycoreutils-3.10-4.amzn2027.0.5  |
|  python3-prompt-toolkit-3.0.52-2.amzn2027  |
|  python3-pyyaml-6.0.3-3.amzn2027  |
|  python3-referencing-0.37.0-2.amzn2027  |
|  python3-rpds-py-0.30.0-2.amzn2027  |
|  python3-ruamel-yaml-clib-0.2.15-2.amzn2027  |
|  python3-setools-4.6.0-5.amzn2027.0.3  |
|  python3-six-1.17.0-3.amzn2027  |
|  python3-wcwidth-0.7.0-2.amzn2027  |
|  python3-3.15.2-1.amzn2027.0.3  |
|  selinux-policy-targeted-45.23-5.amzn2027  |
|  selinux-policy-45.23-5.amzn2027  |
|  shadow-utils-2:4.19.0-7.amzn2027.0.10  |
|  sqlite-libs-3.54.1-1.amzn2027.0.2  |
|  sudo-1.9.17-1.p2.amzn2027.0.7  |
|  system-release-2027.0.20261204-0.amzn2027  |
|  zstd-1.5.7-2.amzn2027.0.2  |

### Minimal Kernel 7.3 AMI
<a name="amis-2027.0.20261204.Minimal-Kernel-7-3-AMI"></a>

This section provides details about new/updated packages in Minimal Kernel 7.3 AMI.

| Package |
| --- |
|  amazon-linux-repo-s3-2027.0.20261204-0.amzn2027  |
|  audit-libs-4.1.3-1.amzn2027.0.4  |
|  audit-rules-4.1.3-1.amzn2027.0.4  |
|  audit-4.1.3-1.amzn2027.0.4  |
|  awscli-2-2.36.47-1.amzn2027.0.5  |
|  dbus-common-1:1.16.4-1.amzn2027  |
|  dbus-libs-1:1.16.4-1.amzn2027  |
|  dbus-1:1.16.4-1.amzn2027  |
|  dnf5-5.4.2.1-38.amzn2027.0.4  |
|  ec2-utils-2.2.0-1.amzn2027.0.6  |
|  elfutils-libelf-0.195-1.amzn2027.0.2  |
|  glib2-2.90.1-1.amzn2027  |
|  grub2-common-1:2.12-58.amzn2027.0.8  |
|  grub2-efi-x64-ec2-1:2.12-58.amzn2027.0.8  |
|  grub2-pc-modules-1:2.12-58.amzn2027.0.8  |
|  grub2-tools-minimal-1:2.12-58.amzn2027.0.8  |
|  grub2-tools-1:2.12-58.amzn2027.0.8  |
|  kernel7.3-7.3.5-21.167.amzn2027  |
|  libdnf5-cli-5.4.2.1-38.amzn2027.0.4  |
|  libdnf5-5.4.2.1-38.amzn2027.0.4  |
|  libevent-2.1.12-16.amzn2027.0.7  |
|  libnghttp2-1.68.0-3.amzn2027.0.6  |
|  libpsl-0.21.5-1.amzn2027.0.4  |
|  libselinux-utils-3.10-1.amzn2027.0.3  |
|  libselinux-3.10-1.amzn2027.0.3  |
|  libsemanage-3.10-1.amzn2027.0.3  |
|  libzstd-1.5.7-2.amzn2027.0.2  |
|  openssl-fips-provider-latest-1:3.5.8-5.amzn2027  |
|  openssl-libs-1:3.5.8-5.amzn2027  |
|  openssl-1:3.5.8-5.amzn2027  |
|  policycoreutils-python-utils-3.10-4.amzn2027.0.5  |
|  policycoreutils-3.10-4.amzn2027.0.5  |
|  python3-attrs-26.1.0-2.amzn2027  |
|  python3-audit-4.1.3-1.amzn2027.0.4  |
|  python3-certifi-2026.01.04-3.amzn2027  |
|  python3-cffi-2.0.0-2.amzn2027  |
|  python3-charset-normalizer-3.4.9-2.amzn2027  |
|  python3-colorama-0.4.6-3.amzn2027  |
|  python3-dateutil-1:2.9.0.post0-2.amzn2027  |
|  python3-docutils-0.21.2-3.amzn2027  |
|  python3-idna-3.11-3.amzn2027  |
|  python3-libs-3.15.2-1.amzn2027.0.3  |
|  python3-libselinux-3.10-1.amzn2027.0.3  |
|  python3-libsemanage-3.10-1.amzn2027.0.3  |
|  python3-markupsafe-3.0.2-3.amzn2027  |
|  python3-policycoreutils-3.10-4.amzn2027.0.5  |
|  python3-prompt-toolkit-3.0.52-2.amzn2027  |
|  python3-pycparser-3.00-2.amzn2027  |
|  python3-pyyaml-6.0.3-3.amzn2027  |
|  python3-referencing-0.37.0-2.amzn2027  |
|  python3-rpds-py-0.30.0-2.amzn2027  |
|  python3-ruamel-yaml-clib-0.2.15-2.amzn2027  |
|  python3-setools-4.6.0-5.amzn2027.0.3  |
|  python3-six-1.17.0-3.amzn2027  |
|  python3-wcwidth-0.7.0-2.amzn2027  |
|  python3-3.15.2-1.amzn2027.0.3  |
|  selinux-policy-targeted-45.23-5.amzn2027  |
|  selinux-policy-45.23-5.amzn2027  |
|  shadow-utils-2:4.19.0-7.amzn2027.0.10  |
|  sqlite-libs-3.54.1-1.amzn2027.0.2  |
|  sudo-1.9.17-1.p2.amzn2027.0.7  |
|  system-release-2027.0.20261204-0.amzn2027  |
|  zstd-1.5.7-2.amzn2027.0.2  |

### Default Container
<a name="amis-2027.0.20261204.Default-Container"></a>

This section provides details about new/updated packages in Default Container.

| Package |
| --- |
|  amazon-linux-repo-cdn-2027.0.20261204-0.amzn2027  |
|  dnf5-5.4.2.1-38.amzn2027.0.4  |
|  glib2-2.90.1-1.amzn2027  |
|  libdnf5-cli-5.4.2.1-38.amzn2027.0.4  |
|  libdnf5-5.4.2.1-38.amzn2027.0.4  |
|  libnghttp2-1.68.0-3.amzn2027.0.6  |
|  libpsl-0.21.5-1.amzn2027.0.4  |
|  libselinux-3.10-1.amzn2027.0.3  |
|  libzstd-1.5.7-2.amzn2027.0.2  |
|  openssl-fips-provider-latest-1:3.5.8-5.amzn2027  |
|  openssl-libs-1:3.5.8-5.amzn2027  |
|  sqlite-libs-3.54.1-1.amzn2027.0.2  |
|  system-release-2027.0.20261204-0.amzn2027  |

### Minimal Container
<a name="amis-2027.0.20261204.Minimal-Container"></a>

This section provides details about new/updated packages in Minimal Container.

| Package |
| --- |
|  amazon-linux-repo-cdn-2027.0.20261204-0.amzn2027  |
|  dnf5-5.4.2.1-38.amzn2027.0.4  |
|  glib2-2.90.1-1.amzn2027  |
|  libdnf5-cli-5.4.2.1-38.amzn2027.0.4  |
|  libdnf5-5.4.2.1-38.amzn2027.0.4  |
|  libnghttp2-1.68.0-3.amzn2027.0.6  |
|  libpsl-0.21.5-1.amzn2027.0.4  |
|  libselinux-3.10-1.amzn2027.0.3  |
|  libzstd-1.5.7-2.amzn2027.0.2  |
|  openssl-fips-provider-latest-1:3.5.8-5.amzn2027  |
|  openssl-libs-1:3.5.8-5.amzn2027  |
|  sqlite-libs-3.54.1-1.amzn2027.0.2  |
|  system-release-2027.0.20261204-0.amzn2027  |

## Contact us
<a name="amis-2027.0.20261204.contact-us"></a>

**Important**
 If you want to report a vulnerability or have a security concern regarding AWS cloud services or open source projects, contact AWS Security using the [Vulnerability Reporting page](https://aws.amazon.com/security/vulnerability-reporting/)

We use GitHub issues to gather feedback about AL2027 and to track bug reports and feature requests. You can look at [existing issues on GitHub](https://github.com/amazonlinux/amazon-linux-2027/issues) to see whether your concern is already known. If it is not, open a [new issue on GitHub](https://github.com/amazonlinux/amazon-linux-2027/issues/new/choose).

If you only have questions about AL2027, start or join a [discussion on GitHub](https://github.com/amazonlinux/amazon-linux-2027/discussions). Feedback on AL2027 can also be provided through your designated AWS representative.
