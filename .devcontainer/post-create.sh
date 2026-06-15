#!/bin/bash

if command -v code >/dev/null 2>&1; then
  sudo code --uninstall-extension eamodio.gitlens || true
fi

git config core.fileMode false

git config pull.rebase true

pip install --upgrade pip
pip install pytest