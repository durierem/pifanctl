#!/bin/sh

set -e
set -u
set -x

cwd=$(dirname $0)
prefix=/opt/pifanctl
python=$(whereis python3)

venv=$prefix/.venv
vpython=$venv/bin/python
vpip=$venv/bin/pip

mkdir -p $prefix
cp -r * $prefix
python3 -m venv $venv
$vpip install -r $prefix/requirements.txt

#TODO construct and link systemd service
cp pifan.service.template pifan.service
sed -i "s|{EXEC_START}|$vpython $prefix/pifanctl.py|g" pifan.service

service=/etc/systemd/system/pifan.service
if [ -f $service ]; then rm $service; fi
cp pifan.service $service
rm pifan.service

