#!/bin/bash
set -e

cd Gym_Management
python manage.py collectstatic --noinput
python manage.py migrate --noinput
