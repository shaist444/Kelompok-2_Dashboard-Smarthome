from django.shortcuts import render, redirect, get_object_or_404
from datetime import datetime
import random
 
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
 
from .devices import Lamp, AC, CCTV, SmartDoor, VacuumCleaner
from .models import Device, ActivityLog
from .forms import DeviceForm
from django.contrib import messages
 
 
# ✅ Fix: buat OOP object sekali, tapi status selalu disync dari DB
lamp = Lamp(
    1,
    "Living Room",
    "Philips"
)

ac = AC(
    2,
    "Bedroom",
    "LG"
)

cctv = CCTV(
    3,
    "Outdoor",
    "Hikvision"
)

door = SmartDoor(
    4,
    "Main Gate",
    "Samsung"
)

vacuum = VacuumCleaner(
    5,
    "Robot Vacuum",
    "Xiaomi"
)
 
 
def sync_devices_from_db():
    """Sinkronisasi status OOP object dari database."""
    try:
        lamp.set_status(Device.objects.filter(device_type='Lamp').first().status
                        if Device.objects.filter(device_type='Lamp').exists() else False)
        ac.set_status(Device.objects.filter(device_type='AC').first().status
                      if Device.objects.filter(device_type='AC').exists() else False)
        cctv.set_status(Device.objects.filter(device_type='CCTV').first().status
                        if Device.objects.filter(device_type='CCTV').exists() else False)
        door.set_status(Device.objects.filter(device_type='Door').first().status
                        if Device.objects.filter(device_type='Door').exists() else False)
        vacuum.set_status(
    Device.objects.filter(device_type='Vacuum').first().status
    if Device.objects.filter(device_type='Vacuum').exists()
    else False
)
    except Exception:
        pass
 
 
def sync_device_to_db(device_type, new_status):
    """Simpan perubahan status OOP object ke database."""
    Device.objects.filter(device_type=device_type).update(status=new_status)
 
 
@login_required
def index(request):
 
    # ✅ Fix: load status dari DB dulu setiap request
    sync_devices_from_db()
 
    # TOGGLE DEVICE + ✅ Fix: simpan balik ke DB
    if request.GET.get('toggle_lamp'):
        lamp.set_status(not lamp.get_status())
        sync_device_to_db('Lamp', lamp.get_status())
        ActivityLog.objects.create(
            message=f"Lamp {'ON' if lamp.get_status() else 'OFF'}"
        )
 
    if request.GET.get('toggle_ac'):
        ac.set_status(not ac.get_status())
        sync_device_to_db('AC', ac.get_status())
        ActivityLog.objects.create(
            message=f"AC {'ON' if ac.get_status() else 'OFF'}"
        )
 
    if request.GET.get('toggle_cctv'):
        cctv.set_status(not cctv.get_status())
        sync_device_to_db('CCTV', cctv.get_status())
        ActivityLog.objects.create(
            message=f"CCTV {'Monitoring' if cctv.get_status() else 'Offline'}"
        )
 
    if request.GET.get('toggle_door'):
        door.set_status(not door.get_status())
        sync_device_to_db('Door', door.get_status())
        ActivityLog.objects.create(
            message=f"Smart Door {'Locked' if door.get_status() else 'Unlocked'}"
        )
    if request.GET.get('toggle_vacuum'):
        vacuum.set_status(not vacuum.get_status())

    sync_device_to_db(
        'Vacuum',
        vacuum.get_status()
    )

    ActivityLog.objects.create(
        message=f"Vacuum Cleaner {'Cleaning' if vacuum.get_status() else 'Docked'}"
    )
 
    now = datetime.now()
 
    # RANDOM DATA
    temperature = random.randint(20, 30)
    humidity    = random.randint(60, 90)
    energy      = random.randint(200, 500)
    cpu_usage   = random.randint(20, 95)
    ram_usage   = random.randint(30, 90)
 
    # WEATHER
    weather = random.choice([
        "Cyber Storm", "Neon Rain", "Cloudy", "Sunny", "Thunder Alert"
    ])
 
    # CAMERA STATUS
    camera_status = random.choice([
        "Monitoring Active", "Motion Detected",
        "No Threat Detected", "Night Vision Enabled"
    ])
 
    # AI COMMANDS
    current_command = random.choice([
        "Optimizing energy usage...",
        "Scanning smart devices...",
        "Security protocol enabled...",
        "Analyzing temperature data...",
        "Monitoring all systems..."
    ])
 
    # AI AUTOMATION
    ai_action = "System Stable"
    if temperature > 27:
        ac.set_status(True)
        sync_device_to_db('AC', True)
        ai_action = "AI activated cooling system"
    elif temperature < 22:
        ac.set_status(False)
        sync_device_to_db('AC', False)
        ai_action = "AI optimized power usage"
 
    # SYSTEM STATUS
    system_status = "OPTIMAL"
    if cpu_usage > 80:
        system_status = "HIGH CPU LOAD"
    elif ram_usage > 80:
        system_status = "HIGH MEMORY USAGE"
 
    # ENERGY STATUS
    energy_status = "NORMAL"
    if energy > 400:
        energy_status = "HIGH USAGE"
    elif energy < 250:
        energy_status = "LOW POWER"
 
    # DEVICES
    devices = Device.objects.all()
 
    # ALERT
    offline_devices = devices.filter(status=False)
    alert_message = None
    if offline_devices.exists():
        alert_message = f"{offline_devices.count()} device offline!"
 
    # SEARCH
    search      = request.GET.get('search')
    device_type = request.GET.get('type')
 
    if search:
        devices = devices.filter(name__icontains=search)
    if device_type:
        devices = devices.filter(device_type=device_type)
 
    # STATISTICS
    device_count  = devices.count()
    online_count  = devices.filter(status=True).count()
    offline_count = devices.filter(status=False).count()
 
    # ACTIVITY LOGS
    logs = ActivityLog.objects.order_by('-created_at')[:5]
 
    live_notification = random.choice([
        "⚡ Energy usage optimized",
        "🔒 Security system active",
        "📡 All devices connected",
        "🧠 AI monitoring enabled",
        "🎥 Camera scanning environment"
    ])
 
    context = {
        'lamp_status':    'ON' if lamp.get_status() else 'OFF',
        'ac_status':      'ON' if ac.get_status() else 'OFF',
        'lamp_info':      lamp.device_info(),
        'ac_info':        ac.device_info(),
        'cctv_info':      cctv.device_info(),
        'door_info':      door.device_info(),
        'temperature':    temperature,
        'humidity':       humidity,
        'energy':         energy,
        'weather':        weather,
        'time':           now.strftime("%H:%M:%S"),
        'date':           now.strftime("%d %B %Y"),
        'energy_percent': random.randint(40, 100),
        'devices':        devices,
        'device_count':   device_count,
        'search':         search,
        'selected_type':  device_type,
        'alert_message':  alert_message,
        'online_count':   online_count,
        'offline_count':  offline_count,
        'ai_action':      ai_action,
        'logs':           logs,
        'energy_status':  energy_status,
        'cpu_usage':      cpu_usage,
        'ram_usage':      ram_usage,
        'system_status':  system_status,
        'camera_status':  camera_status,
        'current_command': current_command,
        'live_notification': live_notification,
        'lamp': lamp,
        'ac':   ac,
        'cctv': cctv,
        'door': door,
        'vacuum_status': vacuum.get_status(),
        'vacuum_info': vacuum.device_info(),
    }
 
    return render(request, 'dashboard/index.html', context)
 
 
@login_required
def add_device(request):
    form = DeviceForm()
    if request.method == 'POST':
        form = DeviceForm(request.POST)
        if form.is_valid():
            form.save()
            ActivityLog.objects.create(message="New device added")
            return redirect('index')
    return render(request, 'dashboard/add_device.html', {'form': form})
 
 
@login_required
def delete_device(request, device_id):
    # ✅ Fix: sudah pakai get_object_or_404 (tidak crash kalau ID tidak ada)
    device = get_object_or_404(Device, id=device_id)
    ActivityLog.objects.create(message=f"{device.name} deleted")
    device.delete()
    return redirect('index')
 
 
@login_required
def edit_device(request, device_id):
    # ✅ Fix: ganti .get() → get_object_or_404
    device = get_object_or_404(Device, id=device_id)
    form = DeviceForm(instance=device)
    if request.method == 'POST':
        form = DeviceForm(request.POST, instance=device)
        if form.is_valid():
            form.save()
            ActivityLog.objects.create(message=f"{device.name} updated")
            return redirect('index')
    return render(request, 'dashboard/edit_device.html', {'form': form})
 
 
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, "Username atau password salah")
    return render(request, 'dashboard/login.html')
 
 
def logout_view(request):
    logout(request)
    return redirect('login')



