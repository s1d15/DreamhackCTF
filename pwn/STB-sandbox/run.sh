#!/bin/bash

exec 2>/dev/null 
timeout 120 /sandbox
rm -rf /tmp/*
