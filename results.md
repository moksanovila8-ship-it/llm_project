| Tokens | Val loss | Perplexity | Train loss |
|---|---|---|---|
| 50k | 2.0536 | 7.80 | 1.4014 |
| 100k | 1.9061 | 6.73 | 1.6739 |
| 250k | 1.8761 | 6.53 | 1.8669 |
| 500k | 1.8758 | 6.53 | 1.9015 |




Overriding config with config\train_war_and_peace.py:
out_dir = 'out-war_and_peace'
eval_interval = 250
eval_iters = 200
log_interval = 10

always_save_checkpoint = False
wandb_log = False

dataset = 'war_and_peace'
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.0

learning_rate = 1e-3
max_iters = 2000
lr_decay_iters = 2000
min_lr = 1e-4

device = 'cpu'
compile = False
warmup_iters = 100
tokens per iteration will be: 768
found vocab_size = 50257 (inside data\war_and_peace\meta.pkl)
Initializing a new model from scratch
number of parameters: 7.22M
D:\project_llm\nanoGPT\train.py:196: FutureWarning: `torch.cuda.amp.GradScaler(args...)` is deprecated. Please use `torch.amp.GradScaler('cuda', args...)` instead.
  scaler = torch.cuda.amp.GradScaler(enabled=(dtype == 'float16'))
D:\project_llm\nanogpt-env\Lib\site-packages\torch\cuda\amp\grad_scaler.py:31: UserWarning: torch.cuda.amp.GradScaler is enabled, but CUDA is not available.  Disabling.
  super().__init__(
num decayed parameter tensors: 18, with 7,227,520 parameters
num non-decayed parameter tensors: 9, with 1,152 parameters
using fused AdamW: False
step 0: train loss 10.8581, val loss 10.8652
iter 0: loss 10.8542, time 32991.80ms, mfu -100.00%
iter 10: loss 10.3868, time 265.72ms, mfu 0.04%
iter 20: loss 10.0710, time 234.90ms, mfu 0.04%
iter 30: loss 9.4008, time 251.11ms, mfu 0.04%
iter 40: loss 8.5581, time 253.26ms, mfu 0.04%
iter 50: loss 7.4947, time 267.44ms, mfu 0.04%
iter 60: loss 6.2630, time 226.96ms, mfu 0.04%
iter 70: loss 4.8862, time 253.41ms, mfu 0.04%
iter 80: loss 4.1423, time 244.00ms, mfu 0.04%
iter 90: loss 3.6480, time 249.45ms, mfu 0.04%
iter 100: loss 3.2935, time 244.44ms, mfu 0.04%
iter 110: loss 3.4544, time 243.85ms, mfu 0.04%
iter 120: loss 3.0290, time 259.94ms, mfu 0.04%
iter 130: loss 3.1680, time 254.21ms, mfu 0.04%
iter 140: loss 3.0253, time 251.65ms, mfu 0.04%
iter 150: loss 3.5785, time 237.00ms, mfu 0.04%
iter 160: loss 2.6674, time 264.64ms, mfu 0.04%
iter 170: loss 3.1586, time 221.05ms, mfu 0.04%
iter 180: loss 2.5271, time 259.07ms, mfu 0.04%
iter 190: loss 2.7521, time 256.77ms, mfu 0.04%
iter 200: loss 2.8218, time 248.59ms, mfu 0.04%
iter 210: loss 2.8994, time 249.11ms, mfu 0.04%
iter 220: loss 2.5110, time 239.42ms, mfu 0.04%
iter 230: loss 2.4702, time 241.26ms, mfu 0.04%
iter 240: loss 2.5224, time 237.66ms, mfu 0.04%
step 250: train loss 2.6431, val loss 2.4731
saving checkpoint to out-war_and_peace
iter 250: loss 2.5299, time 32919.01ms, mfu 0.04%
iter 260: loss 2.6108, time 237.97ms, mfu 0.04%
iter 270: loss 2.5588, time 252.00ms, mfu 0.04%
iter 280: loss 2.4957, time 251.40ms, mfu 0.04%
iter 290: loss 2.5779, time 233.58ms, mfu 0.04%
iter 300: loss 2.7387, time 205.07ms, mfu 0.04%
iter 310: loss 2.5205, time 255.83ms, mfu 0.04%
iter 320: loss 2.5261, time 280.06ms, mfu 0.04%
iter 330: loss 2.5469, time 238.67ms, mfu 0.04%
iter 340: loss 2.5479, time 244.86ms, mfu 0.04%
iter 350: loss 2.5139, time 227.08ms, mfu 0.04%
iter 360: loss 2.5885, time 256.99ms, mfu 0.04%
iter 370: loss 2.5615, time 244.08ms, mfu 0.04%
iter 380: loss 2.3317, time 244.10ms, mfu 0.04%
iter 390: loss 2.5613, time 244.89ms, mfu 0.04%
iter 400: loss 2.4951, time 264.92ms, mfu 0.04%
iter 410: loss 2.3078, time 247.00ms, mfu 0.04%
iter 420: loss 2.2537, time 237.63ms, mfu 0.04%
iter 430: loss 2.4187, time 239.49ms, mfu 0.04%
iter 440: loss 2.2711, time 240.56ms, mfu 0.04%
iter 450: loss 2.2563, time 245.93ms, mfu 0.04%
iter 460: loss 2.2709, time 205.89ms, mfu 0.04%
iter 470: loss 2.2601, time 222.84ms, mfu 0.04%
iter 480: loss 2.3014, time 223.55ms, mfu 0.05%
iter 490: loss 2.2147, time 212.07ms, mfu 0.05%
step 500: train loss 2.3033, val loss 2.3316
saving checkpoint to out-war_and_peace
iter 500: loss 2.2877, time 32983.97ms, mfu 0.04%
iter 510: loss 2.2013, time 258.63ms, mfu 0.04%
iter 520: loss 2.2489, time 260.00ms, mfu 0.04%
iter 530: loss 2.3768, time 248.64ms, mfu 0.04%
iter 540: loss 2.2138, time 237.68ms, mfu 0.04%
iter 550: loss 2.1964, time 236.39ms, mfu 0.04%
iter 560: loss 2.1548, time 219.92ms, mfu 0.04%
iter 570: loss 2.1926, time 273.53ms, mfu 0.04%
iter 580: loss 2.3607, time 252.00ms, mfu 0.04%
iter 590: loss 2.2765, time 254.03ms, mfu 0.04%
iter 600: loss 2.2398, time 256.58ms, mfu 0.04%
iter 610: loss 2.1921, time 264.73ms, mfu 0.04%
iter 620: loss 2.2481, time 258.81ms, mfu 0.04%
iter 630: loss 2.1186, time 249.52ms, mfu 0.04%
iter 640: loss 2.2347, time 253.51ms, mfu 0.04%
iter 650: loss 1.9992, time 259.08ms, mfu 0.04%
iter 660: loss 2.1119, time 240.62ms, mfu 0.04%
iter 670: loss 2.2608, time 177.53ms, mfu 0.04%
iter 680: loss 2.2779, time 253.54ms, mfu 0.04%
iter 690: loss 2.0554, time 253.19ms, mfu 0.04%
iter 700: loss 2.0846, time 260.84ms, mfu 0.04%
iter 710: loss 2.0586, time 251.74ms, mfu 0.04%
iter 720: loss 1.9874, time 250.96ms, mfu 0.04%
iter 730: loss 2.0235, time 246.98ms, mfu 0.04%
iter 740: loss 1.9686, time 246.61ms, mfu 0.04%
step 750: train loss 2.0692, val loss 2.1945
saving checkpoint to out-war_and_peace
iter 750: loss 2.2020, time 33321.24ms, mfu 0.04%
iter 760: loss 2.1076, time 255.52ms, mfu 0.04%
iter 770: loss 2.1192, time 239.71ms, mfu 0.04%
iter 780: loss 2.0013, time 257.58ms, mfu 0.04%
iter 790: loss 1.9541, time 251.47ms, mfu 0.04%
iter 800: loss 2.0465, time 239.23ms, mfu 0.04%
iter 810: loss 1.9394, time 245.78ms, mfu 0.04%
iter 820: loss 2.0861, time 251.39ms, mfu 0.04%
iter 830: loss 2.0878, time 228.49ms, mfu 0.04%
iter 840: loss 1.9128, time 276.74ms, mfu 0.04%
iter 850: loss 1.9425, time 258.73ms, mfu 0.04%
iter 860: loss 2.0103, time 257.52ms, mfu 0.04%
iter 870: loss 1.9991, time 256.64ms, mfu 0.04%
iter 880: loss 1.7322, time 246.46ms, mfu 0.04%
iter 890: loss 1.9217, time 187.57ms, mfu 0.04%
iter 900: loss 1.9286, time 245.56ms, mfu 0.04%
iter 910: loss 1.9724, time 257.57ms, mfu 0.04%
iter 920: loss 1.8600, time 252.82ms, mfu 0.04%
iter 930: loss 1.9712, time 257.00ms, mfu 0.04%
iter 940: loss 1.7967, time 253.76ms, mfu 0.04%
iter 950: loss 1.9535, time 252.00ms, mfu 0.04%
iter 960: loss 1.7931, time 250.76ms, mfu 0.04%
iter 970: loss 1.9837, time 249.18ms, mfu 0.04%
iter 980: loss 1.8513, time 257.69ms, mfu 0.04%
iter 990: loss 2.0014, time 263.77ms, mfu 0.04%
step 1000: train loss 1.8584, val loss 2.1184
saving checkpoint to out-war_and_peace
iter 1000: loss 1.8115, time 32817.49ms, mfu 0.04%
iter 1010: loss 1.8169, time 248.31ms, mfu 0.04%
iter 1020: loss 1.7850, time 251.53ms, mfu 0.04%
iter 1030: loss 1.9545, time 197.58ms, mfu 0.04%
iter 1040: loss 1.9009, time 230.05ms, mfu 0.04%
iter 1050: loss 1.8192, time 208.89ms, mfu 0.04%
iter 1060: loss 1.8501, time 244.17ms, mfu 0.04%
iter 1070: loss 1.7860, time 247.43ms, mfu 0.04%
iter 1080: loss 1.9180, time 244.31ms, mfu 0.04%
iter 1090: loss 1.7606, time 255.50ms, mfu 0.04%
iter 1100: loss 1.9218, time 220.25ms, mfu 0.04%
iter 1110: loss 1.7339, time 250.15ms, mfu 0.04%
iter 1120: loss 1.6637, time 189.65ms, mfu 0.04%
iter 1130: loss 1.7949, time 248.54ms, mfu 0.04%
iter 1140: loss 1.8382, time 237.02ms, mfu 0.04%
iter 1150: loss 1.7472, time 256.57ms, mfu 0.04%
iter 1160: loss 1.6477, time 253.88ms, mfu 0.04%
iter 1170: loss 1.7981, time 251.48ms, mfu 0.04%
iter 1180: loss 1.7345, time 246.80ms, mfu 0.04%
iter 1190: loss 1.6980, time 244.30ms, mfu 0.04%
iter 1200: loss 1.7863, time 288.02ms, mfu 0.04%
iter 1210: loss 1.6491, time 250.87ms, mfu 0.04%
iter 1220: loss 1.7158, time 254.12ms, mfu 0.04%
iter 1230: loss 1.6314, time 244.16ms, mfu 0.04%
iter 1240: loss 1.6146, time 223.01ms, mfu 0.04%
step 1250: train loss 1.6930, val loss 2.0894
saving checkpoint to out-war_and_peace
iter 1250: loss 1.6842, time 32531.77ms, mfu 0.04%
iter 1260: loss 1.5558, time 239.90ms, mfu 0.04%
iter 1270: loss 1.5137, time 259.02ms, mfu 0.04%
iter 1280: loss 1.6035, time 249.58ms, mfu 0.04%
iter 1290: loss 1.6735, time 256.53ms, mfu 0.04%
iter 1300: loss 1.5783, time 251.09ms, mfu 0.04%
iter 1310: loss 1.5152, time 218.00ms, mfu 0.04%
iter 1320: loss 1.5638, time 247.31ms, mfu 0.04%
iter 1330: loss 1.7342, time 248.41ms, mfu 0.04%
iter 1340: loss 1.6173, time 253.20ms, mfu 0.04%
iter 1350: loss 1.6679, time 250.51ms, mfu 0.04%
iter 1360: loss 1.5533, time 261.04ms, mfu 0.04%
iter 1370: loss 1.7049, time 265.49ms, mfu 0.04%
iter 1380: loss 1.5707, time 255.99ms, mfu 0.04%
iter 1390: loss 1.5836, time 248.55ms, mfu 0.04%
iter 1400: loss 1.5998, time 248.65ms, mfu 0.04%
iter 1410: loss 1.6319, time 255.02ms, mfu 0.04%
iter 1420: loss 1.5907, time 254.51ms, mfu 0.04%
iter 1430: loss 1.6722, time 242.41ms, mfu 0.04%
iter 1440: loss 1.5833, time 251.80ms, mfu 0.04%
iter 1450: loss 1.6202, time 221.53ms, mfu 0.04%
iter 1460: loss 1.5319, time 249.02ms, mfu 0.04%
iter 1470: loss 1.6156, time 245.53ms, mfu 0.04%
iter 1480: loss 1.4983, time 255.59ms, mfu 0.04%
iter 1490: loss 1.5617, time 268.51ms, mfu 0.04%
step 1500: train loss 1.5657, val loss 2.0729
saving checkpoint to out-war_and_peace
iter 1500: loss 1.3793, time 32970.65ms, mfu 0.04%
iter 1510: loss 1.5495, time 247.53ms, mfu 0.04%
iter 1520: loss 1.4934, time 256.43ms, mfu 0.04%
iter 1530: loss 1.6809, time 217.08ms, mfu 0.04%
iter 1540: loss 1.4676, time 205.43ms, mfu 0.04%
iter 1550: loss 1.5239, time 236.96ms, mfu 0.04%
iter 1560: loss 1.5009, time 252.68ms, mfu 0.04%
iter 1570: loss 1.5240, time 249.93ms, mfu 0.04%
iter 1580: loss 1.4501, time 253.04ms, mfu 0.04%
iter 1590: loss 1.6155, time 251.90ms, mfu 0.04%
iter 1600: loss 1.4898, time 232.15ms, mfu 0.04%
iter 1610: loss 1.5213, time 264.96ms, mfu 0.04%
iter 1620: loss 1.4352, time 247.59ms, mfu 0.04%
iter 1630: loss 1.5680, time 253.69ms, mfu 0.04%
iter 1640: loss 1.5262, time 260.03ms, mfu 0.04%
iter 1650: loss 1.5153, time 248.20ms, mfu 0.04%
iter 1660: loss 1.5483, time 247.21ms, mfu 0.04%
iter 1670: loss 1.5364, time 235.58ms, mfu 0.04%
iter 1680: loss 1.5404, time 248.13ms, mfu 0.04%
iter 1690: loss 1.5598, time 226.68ms, mfu 0.04%
iter 1700: loss 1.4420, time 254.01ms, mfu 0.04%
iter 1710: loss 1.5329, time 234.51ms, mfu 0.04%
iter 1720: loss 1.5199, time 245.80ms, mfu 0.04%
iter 1730: loss 1.5246, time 251.08ms, mfu 0.04%
iter 1740: loss 1.5476, time 217.79ms, mfu 0.04%
step 1750: train loss 1.4618, val loss 2.0584
saving checkpoint to out-war_and_peace
iter 1750: loss 1.5134, time 28464.29ms, mfu 0.04%
iter 1760: loss 1.4461, time 221.71ms, mfu 0.04%
iter 1770: loss 1.5727, time 221.97ms, mfu 0.04%
iter 1780: loss 1.4864, time 230.99ms, mfu 0.04%
iter 1790: loss 1.4322, time 215.20ms, mfu 0.04%
iter 1800: loss 1.4253, time 220.81ms, mfu 0.04%
iter 1810: loss 1.3995, time 214.05ms, mfu 0.04%
iter 1820: loss 1.5715, time 212.46ms, mfu 0.04%
iter 1830: loss 1.3041, time 209.81ms, mfu 0.05%
iter 1840: loss 1.4077, time 207.04ms, mfu 0.05%
iter 1850: loss 1.5077, time 219.82ms, mfu 0.05%
iter 1860: loss 1.5277, time 205.15ms, mfu 0.05%
iter 1870: loss 1.5094, time 219.97ms, mfu 0.05%
iter 1880: loss 1.4179, time 213.31ms, mfu 0.05%
iter 1890: loss 1.5076, time 232.25ms, mfu 0.05%
iter 1900: loss 1.4444, time 227.83ms, mfu 0.05%
iter 1910: loss 1.3459, time 221.48ms, mfu 0.05%
iter 1920: loss 1.4124, time 206.98ms, mfu 0.05%
iter 1930: loss 1.4782, time 228.30ms, mfu 0.05%
iter 1940: loss 1.4680, time 228.79ms, mfu 0.05%
iter 1950: loss 1.4246, time 225.28ms, mfu 0.05%
iter 1960: loss 1.3317, time 215.25ms, mfu 0.05%
iter 1970: loss 1.4418, time 223.31ms, mfu 0.05%
iter 1980: loss 1.4562, time 211.99ms, mfu 0.05%
iter 1990: loss 1.4498, time 216.88ms, mfu 0.05%
step 2000: train loss 1.4014, val loss 2.0536
saving checkpoint to out-war_and_peace
iter 2000: loss 1.3046, time 28286.10ms, mfu 0.04%
  )































(nanogpt-env) PS D:\project_llm\nanoGPT> python train.py config\train_war_and_peace.py
Overriding config with config\train_war_and_peace.py:
out_dir = 'out-war_and_peace'
eval_interval = 250
eval_iters = 200
log_interval = 10

always_save_checkpoint = False
wandb_log = False

dataset = 'war_and_peace'
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.0

learning_rate = 1e-3
max_iters = 2000
lr_decay_iters = 2000
min_lr = 1e-4

device = 'cpu'
compile = False
warmup_iters = 100
tokens per iteration will be: 768
found vocab_size = 50257 (inside data\war_and_peace\meta.pkl)
Initializing a new model from scratch
number of parameters: 7.22M
D:\project_llm\nanoGPT\train.py:196: FutureWarning: `torch.cuda.amp.GradScaler(args...)` is deprecated. Please use `torch.amp.GradScaler('cuda', args...)` instead.
  scaler = torch.cuda.amp.GradScaler(enabled=(dtype == 'float16'))
D:\project_llm\nanogpt-env\Lib\site-packages\torch\cuda\amp\grad_scaler.py:31: UserWarning: torch.cuda.amp.GradScaler is enabled, but CUDA is not available.  Disabling.
  super().__init__(
num decayed parameter tensors: 18, with 7,227,520 parameters
num non-decayed parameter tensors: 9, with 1,152 parameters
using fused AdamW: False
step 0: train loss 10.8598, val loss 10.8652
iter 0: loss 10.8522, time 28469.86ms, mfu -100.00%
iter 10: loss 10.3289, time 248.77ms, mfu 0.04%
iter 20: loss 10.0209, time 222.18ms, mfu 0.04%
iter 30: loss 9.3339, time 214.55ms, mfu 0.04%
iter 40: loss 8.6893, time 225.80ms, mfu 0.04%
iter 50: loss 7.3781, time 209.56ms, mfu 0.05%
iter 60: loss 6.4316, time 217.48ms, mfu 0.05%
iter 70: loss 4.9595, time 213.10ms, mfu 0.05%
iter 80: loss 4.0016, time 234.65ms, mfu 0.05%
iter 90: loss 3.7735, time 226.52ms, mfu 0.05%
iter 100: loss 3.3192, time 215.79ms, mfu 0.05%
iter 110: loss 3.2083, time 236.06ms, mfu 0.05%
iter 120: loss 2.7868, time 211.47ms, mfu 0.05%
iter 130: loss 2.6693, time 228.18ms, mfu 0.05%
iter 140: loss 2.7268, time 215.79ms, mfu 0.05%
iter 150: loss 2.5735, time 223.45ms, mfu 0.05%
iter 160: loss 3.0869, time 244.94ms, mfu 0.05%
iter 170: loss 2.8157, time 222.03ms, mfu 0.05%
iter 180: loss 2.6719, time 214.94ms, mfu 0.05%
iter 190: loss 2.5304, time 225.29ms, mfu 0.05%
iter 200: loss 2.6494, time 213.06ms, mfu 0.05%
iter 210: loss 2.6221, time 218.18ms, mfu 0.05%
iter 220: loss 2.4459, time 211.51ms, mfu 0.05%
iter 230: loss 2.8001, time 211.46ms, mfu 0.05%
iter 240: loss 2.7850, time 209.17ms, mfu 0.05%
step 250: train loss 2.6196, val loss 2.4501
saving checkpoint to out-war_and_peace
iter 250: loss 2.6233, time 28306.84ms, mfu 0.04%
iter 260: loss 2.5221, time 227.07ms, mfu 0.04%
iter 270: loss 2.5615, time 236.17ms, mfu 0.04%
iter 280: loss 2.8460, time 214.67ms, mfu 0.05%
iter 290: loss 2.5977, time 207.74ms, mfu 0.05%
iter 300: loss 2.4688, time 227.18ms, mfu 0.05%
iter 310: loss 2.6875, time 225.03ms, mfu 0.05%
iter 320: loss 2.5291, time 236.50ms, mfu 0.05%
iter 330: loss 2.5542, time 211.34ms, mfu 0.05%
iter 340: loss 2.6221, time 217.53ms, mfu 0.05%
iter 350: loss 2.7514, time 217.66ms, mfu 0.05%
iter 360: loss 2.5635, time 222.30ms, mfu 0.05%
iter 370: loss 2.4986, time 207.69ms, mfu 0.05%
iter 380: loss 2.4262, time 220.49ms, mfu 0.05%
iter 390: loss 2.4648, time 222.01ms, mfu 0.05%
iter 400: loss 2.4624, time 248.12ms, mfu 0.05%
iter 410: loss 2.8330, time 212.88ms, mfu 0.05%
iter 420: loss 2.3669, time 239.77ms, mfu 0.05%
iter 430: loss 2.2567, time 210.22ms, mfu 0.05%
iter 440: loss 2.5212, time 213.56ms, mfu 0.05%
iter 450: loss 2.4430, time 223.48ms, mfu 0.05%
iter 460: loss 2.2576, time 213.00ms, mfu 0.05%
iter 470: loss 2.3594, time 231.01ms, mfu 0.05%
iter 480: loss 2.5399, time 218.90ms, mfu 0.05%
iter 490: loss 2.2630, time 211.03ms, mfu 0.05%
step 500: train loss 2.3596, val loss 2.3107
saving checkpoint to out-war_and_peace
iter 500: loss 2.1710, time 28390.27ms, mfu 0.04%
iter 510: loss 2.2881, time 228.80ms, mfu 0.04%
iter 520: loss 2.1273, time 209.44ms, mfu 0.04%
iter 530: loss 2.2844, time 211.54ms, mfu 0.05%
iter 540: loss 2.3653, time 216.93ms, mfu 0.05%
iter 550: loss 2.3758, time 213.08ms, mfu 0.05%
iter 560: loss 2.3758, time 240.33ms, mfu 0.05%
iter 570: loss 2.3584, time 214.86ms, mfu 0.05%
iter 580: loss 2.2597, time 224.79ms, mfu 0.05%
iter 590: loss 2.1856, time 235.72ms, mfu 0.05%
iter 600: loss 2.2214, time 242.44ms, mfu 0.05%
iter 610: loss 2.3358, time 211.61ms, mfu 0.05%
iter 620: loss 2.4089, time 240.33ms, mfu 0.05%
iter 630: loss 2.1920, time 218.85ms, mfu 0.05%
iter 640: loss 2.1654, time 230.68ms, mfu 0.05%
iter 650: loss 2.2967, time 220.38ms, mfu 0.05%
iter 660: loss 2.2205, time 216.00ms, mfu 0.05%
iter 670: loss 2.0978, time 213.16ms, mfu 0.05%
iter 680: loss 2.1568, time 214.12ms, mfu 0.05%
iter 690: loss 2.2353, time 214.11ms, mfu 0.05%
iter 700: loss 2.4002, time 238.97ms, mfu 0.05%
iter 710: loss 2.1383, time 212.58ms, mfu 0.05%
iter 720: loss 2.3555, time 227.01ms, mfu 0.05%
iter 730: loss 2.2237, time 212.37ms, mfu 0.05%
iter 740: loss 2.0878, time 235.25ms, mfu 0.05%
step 750: train loss 2.1526, val loss 2.1626
saving checkpoint to out-war_and_peace
iter 750: loss 2.2539, time 28451.88ms, mfu 0.04%
iter 760: loss 2.0745, time 227.44ms, mfu 0.04%
iter 770: loss 2.1078, time 217.34ms, mfu 0.04%
iter 780: loss 2.3852, time 222.95ms, mfu 0.04%
iter 790: loss 2.1936, time 214.47ms, mfu 0.05%
iter 800: loss 2.2212, time 225.39ms, mfu 0.05%
iter 810: loss 2.1027, time 223.00ms, mfu 0.05%
iter 820: loss 2.2665, time 219.33ms, mfu 0.05%
iter 830: loss 2.1921, time 224.17ms, mfu 0.05%
iter 840: loss 2.1351, time 221.19ms, mfu 0.05%
iter 850: loss 2.2233, time 234.54ms, mfu 0.05%
iter 860: loss 2.0810, time 222.43ms, mfu 0.05%
iter 870: loss 2.0267, time 216.18ms, mfu 0.05%
iter 880: loss 2.1159, time 211.32ms, mfu 0.05%
iter 890: loss 2.0320, time 221.50ms, mfu 0.05%
iter 900: loss 1.9648, time 226.16ms, mfu 0.05%
iter 910: loss 2.0973, time 216.04ms, mfu 0.05%
iter 920: loss 2.0834, time 214.12ms, mfu 0.05%
iter 930: loss 2.1620, time 221.67ms, mfu 0.05%
iter 940: loss 1.9587, time 217.60ms, mfu 0.05%
iter 950: loss 1.9424, time 239.62ms, mfu 0.05%
iter 960: loss 2.0678, time 226.29ms, mfu 0.05%
iter 970: loss 2.1088, time 221.64ms, mfu 0.05%
iter 980: loss 2.1029, time 219.87ms, mfu 0.05%
iter 990: loss 1.8810, time 213.63ms, mfu 0.05%
step 1000: train loss 1.9947, val loss 2.0922
saving checkpoint to out-war_and_peace
iter 1000: loss 1.9012, time 28602.80ms, mfu 0.04%
iter 1010: loss 1.9163, time 225.38ms, mfu 0.04%
iter 1020: loss 1.9426, time 214.95ms, mfu 0.04%
iter 1030: loss 1.9936, time 206.88ms, mfu 0.05%
iter 1040: loss 2.0874, time 228.82ms, mfu 0.05%
iter 1050: loss 1.9444, time 216.83ms, mfu 0.05%
iter 1060: loss 1.8903, time 237.33ms, mfu 0.05%
iter 1070: loss 1.9176, time 217.89ms, mfu 0.05%
iter 1080: loss 1.9191, time 219.98ms, mfu 0.05%
iter 1090: loss 1.9451, time 240.73ms, mfu 0.05%
iter 1100: loss 1.9350, time 222.49ms, mfu 0.05%
iter 1110: loss 1.9496, time 221.19ms, mfu 0.05%
iter 1120: loss 1.9056, time 222.10ms, mfu 0.05%
iter 1130: loss 2.0645, time 214.74ms, mfu 0.05%
iter 1140: loss 1.9707, time 189.60ms, mfu 0.05%
iter 1150: loss 1.9587, time 211.16ms, mfu 0.05%
iter 1160: loss 2.0104, time 212.69ms, mfu 0.05%
iter 1170: loss 1.9916, time 213.79ms, mfu 0.05%
iter 1180: loss 1.9281, time 240.23ms, mfu 0.05%
iter 1190: loss 1.8160, time 224.75ms, mfu 0.05%
iter 1200: loss 2.0171, time 229.11ms, mfu 0.05%
iter 1210: loss 1.7790, time 221.80ms, mfu 0.05%
iter 1220: loss 1.7952, time 220.63ms, mfu 0.05%
iter 1230: loss 1.8362, time 224.19ms, mfu 0.05%
iter 1240: loss 2.0291, time 225.07ms, mfu 0.05%
step 1250: train loss 1.8775, val loss 2.0177
saving checkpoint to out-war_and_peace
iter 1250: loss 1.8642, time 28366.03ms, mfu 0.04%
iter 1260: loss 1.9848, time 220.95ms, mfu 0.04%
iter 1270: loss 1.9438, time 209.72ms, mfu 0.04%
iter 1280: loss 1.9394, time 211.23ms, mfu 0.05%
iter 1290: loss 1.8810, time 215.61ms, mfu 0.05%
iter 1300: loss 1.7444, time 225.03ms, mfu 0.05%
iter 1310: loss 1.9658, time 215.81ms, mfu 0.05%
iter 1320: loss 1.9133, time 217.72ms, mfu 0.05%
iter 1330: loss 1.7672, time 231.99ms, mfu 0.05%
iter 1340: loss 1.5710, time 211.45ms, mfu 0.05%
iter 1350: loss 1.7803, time 192.90ms, mfu 0.05%
iter 1360: loss 1.7800, time 218.52ms, mfu 0.05%
iter 1370: loss 1.8096, time 225.10ms, mfu 0.05%
iter 1380: loss 1.8630, time 224.28ms, mfu 0.05%
iter 1390: loss 1.8348, time 206.07ms, mfu 0.05%
iter 1400: loss 1.9708, time 220.21ms, mfu 0.05%
iter 1410: loss 1.9837, time 217.23ms, mfu 0.05%
iter 1420: loss 1.5678, time 207.21ms, mfu 0.05%
iter 1430: loss 1.8087, time 231.37ms, mfu 0.05%
iter 1440: loss 1.8591, time 230.50ms, mfu 0.05%
iter 1450: loss 1.7895, time 213.07ms, mfu 0.05%
iter 1460: loss 1.7621, time 231.78ms, mfu 0.05%
iter 1470: loss 1.9248, time 217.68ms, mfu 0.05%
iter 1480: loss 1.7230, time 237.00ms, mfu 0.05%
iter 1490: loss 1.7202, time 218.94ms, mfu 0.05%
step 1500: train loss 1.7795, val loss 1.9774
saving checkpoint to out-war_and_peace
iter 1500: loss 1.6536, time 28602.43ms, mfu 0.04%
iter 1510: loss 1.6818, time 230.18ms, mfu 0.04%
iter 1520: loss 1.7977, time 234.10ms, mfu 0.04%
iter 1530: loss 1.7140, time 213.21ms, mfu 0.04%
iter 1540: loss 1.7395, time 190.59ms, mfu 0.05%
iter 1550: loss 1.5951, time 215.56ms, mfu 0.05%
iter 1560: loss 1.9235, time 226.75ms, mfu 0.05%
iter 1570: loss 1.7827, time 218.30ms, mfu 0.05%
iter 1580: loss 1.7085, time 227.65ms, mfu 0.05%
iter 1590: loss 1.6646, time 224.98ms, mfu 0.05%
iter 1600: loss 1.7463, time 233.49ms, mfu 0.05%
iter 1610: loss 1.7153, time 212.75ms, mfu 0.05%
iter 1620: loss 1.5553, time 219.06ms, mfu 0.05%
iter 1630: loss 1.7400, time 233.57ms, mfu 0.05%
iter 1640: loss 1.7504, time 206.27ms, mfu 0.05%
iter 1650: loss 1.9721, time 213.57ms, mfu 0.05%
iter 1660: loss 1.7803, time 210.68ms, mfu 0.05%
iter 1670: loss 1.7455, time 208.95ms, mfu 0.05%
iter 1680: loss 1.6350, time 219.69ms, mfu 0.05%
iter 1690: loss 1.5764, time 217.00ms, mfu 0.05%
iter 1700: loss 1.6137, time 221.88ms, mfu 0.05%
iter 1710: loss 1.8377, time 247.18ms, mfu 0.05%
iter 1720: loss 1.6650, time 229.70ms, mfu 0.05%
iter 1730: loss 1.7672, time 240.99ms, mfu 0.05%
iter 1740: loss 1.7841, time 221.18ms, mfu 0.05%
step 1750: train loss 1.7178, val loss 1.9354
saving checkpoint to out-war_and_peace
iter 1750: loss 1.7675, time 28671.98ms, mfu 0.04%
iter 1760: loss 1.6160, time 232.47ms, mfu 0.04%
iter 1770: loss 1.8138, time 214.34ms, mfu 0.04%
iter 1780: loss 1.6700, time 213.97ms, mfu 0.04%
iter 1790: loss 1.6588, time 215.70ms, mfu 0.05%
iter 1800: loss 1.6757, time 224.90ms, mfu 0.05%
iter 1810: loss 1.7676, time 219.75ms, mfu 0.05%
iter 1820: loss 1.6128, time 212.63ms, mfu 0.05%
iter 1830: loss 1.7193, time 218.44ms, mfu 0.05%
iter 1840: loss 1.7820, time 219.73ms, mfu 0.05%
iter 1850: loss 1.5581, time 212.01ms, mfu 0.05%
iter 1860: loss 1.6701, time 217.33ms, mfu 0.05%
iter 1870: loss 1.5969, time 224.92ms, mfu 0.05%
iter 1880: loss 1.6039, time 211.87ms, mfu 0.05%
iter 1890: loss 1.5932, time 234.84ms, mfu 0.05%
iter 1900: loss 1.8026, time 230.87ms, mfu 0.05%
iter 1910: loss 1.7808, time 233.98ms, mfu 0.05%
iter 1920: loss 1.7372, time 237.83ms, mfu 0.05%
iter 1930: loss 1.7085, time 211.46ms, mfu 0.05%
iter 1940: loss 1.8244, time 209.49ms, mfu 0.05%
iter 1950: loss 1.7469, time 219.03ms, mfu 0.05%
iter 1960: loss 1.6964, time 217.00ms, mfu 0.05%
iter 1970: loss 1.9085, time 211.01ms, mfu 0.05%
iter 1980: loss 1.7382, time 218.58ms, mfu 0.05%
iter 1990: loss 1.6990, time 211.79ms, mfu 0.05%
step 2000: train loss 1.6739, val loss 1.9061
saving checkpoint to out-war_and_peace
iter 2000: loss 1.6938, time 28357.92ms, mfu 0.04%









































(nanogpt-env) PS D:\project_llm\nanoGPT> python train.py config\train_war_and_peace.py
Overriding config with config\train_war_and_peace.py:
out_dir = 'out-war_and_peace'
eval_interval = 250
eval_iters = 200
log_interval = 10

always_save_checkpoint = False
wandb_log = False

dataset = 'war_and_peace'
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.0

learning_rate = 1e-3
max_iters = 2000
lr_decay_iters = 2000
min_lr = 1e-4

device = 'cpu'
compile = False
warmup_iters = 100
tokens per iteration will be: 768
found vocab_size = 50257 (inside data\war_and_peace\meta.pkl)
Initializing a new model from scratch
number of parameters: 7.22M
D:\project_llm\nanoGPT\train.py:196: FutureWarning: `torch.cuda.amp.GradScaler(args...)` is deprecated. Please use `torch.amp.GradScaler('cuda', args...)` instead.
  scaler = torch.cuda.amp.GradScaler(enabled=(dtype == 'float16'))
D:\project_llm\nanogpt-env\Lib\site-packages\torch\cuda\amp\grad_scaler.py:31: UserWarning: torch.cuda.amp.GradScaler is enabled, but CUDA is not available.  Disabling.
  super().__init__(
num decayed parameter tensors: 18, with 7,227,520 parameters
num non-decayed parameter tensors: 9, with 1,152 parameters
using fused AdamW: False
step 0: train loss 10.8612, val loss 10.8652
iter 0: loss 10.8526, time 28433.93ms, mfu -100.00%
iter 10: loss 10.3615, time 242.99ms, mfu 0.04%
iter 20: loss 10.0811, time 241.21ms, mfu 0.04%
iter 30: loss 9.4754, time 229.49ms, mfu 0.04%
iter 40: loss 8.4317, time 238.77ms, mfu 0.04%
iter 50: loss 7.3373, time 235.22ms, mfu 0.04%
iter 60: loss 6.0528, time 217.20ms, mfu 0.05%
iter 70: loss 5.1354, time 238.72ms, mfu 0.05%
iter 80: loss 4.1186, time 234.76ms, mfu 0.05%
iter 90: loss 3.4997, time 236.99ms, mfu 0.05%
iter 100: loss 3.1399, time 216.16ms, mfu 0.05%
iter 110: loss 3.0526, time 217.95ms, mfu 0.05%
iter 120: loss 2.7698, time 245.09ms, mfu 0.05%
iter 130: loss 3.8936, time 233.42ms, mfu 0.05%
iter 140: loss 2.9745, time 222.84ms, mfu 0.05%
iter 150: loss 2.5624, time 219.12ms, mfu 0.05%
iter 160: loss 2.5549, time 232.28ms, mfu 0.05%
iter 170: loss 3.3218, time 219.72ms, mfu 0.05%
iter 180: loss 2.5837, time 211.01ms, mfu 0.05%
iter 190: loss 2.7099, time 242.97ms, mfu 0.05%
iter 200: loss 2.8839, time 226.69ms, mfu 0.05%
iter 210: loss 2.9029, time 221.32ms, mfu 0.05%
iter 220: loss 2.5748, time 225.49ms, mfu 0.05%
iter 230: loss 2.5772, time 219.74ms, mfu 0.05%
iter 240: loss 2.8391, time 219.50ms, mfu 0.05%
step 250: train loss 2.6391, val loss 2.4522
saving checkpoint to out-war_and_peace
iter 250: loss 2.4114, time 28474.63ms, mfu 0.04%
iter 260: loss 2.8024, time 225.93ms, mfu 0.04%
iter 270: loss 2.6366, time 233.24ms, mfu 0.04%
iter 280: loss 2.3816, time 238.73ms, mfu 0.04%
iter 290: loss 2.7109, time 235.71ms, mfu 0.04%
iter 300: loss 2.6190, time 239.37ms, mfu 0.04%
iter 310: loss 2.6628, time 211.95ms, mfu 0.04%
iter 320: loss 2.5642, time 217.54ms, mfu 0.05%
iter 330: loss 2.7215, time 218.74ms, mfu 0.05%
iter 340: loss 2.7687, time 228.09ms, mfu 0.05%
iter 350: loss 2.4998, time 216.54ms, mfu 0.05%
iter 360: loss 2.8535, time 232.22ms, mfu 0.05%
iter 370: loss 2.4657, time 228.08ms, mfu 0.05%
iter 380: loss 2.4251, time 222.72ms, mfu 0.05%
iter 390: loss 2.6502, time 230.67ms, mfu 0.05%
iter 400: loss 2.3599, time 222.80ms, mfu 0.05%
iter 410: loss 2.5600, time 222.31ms, mfu 0.05%
iter 420: loss 2.4248, time 229.17ms, mfu 0.05%
iter 430: loss 2.5298, time 231.92ms, mfu 0.05%
iter 440: loss 2.5439, time 225.70ms, mfu 0.05%
iter 450: loss 2.2968, time 206.60ms, mfu 0.05%
iter 460: loss 2.5518, time 219.03ms, mfu 0.05%
iter 470: loss 2.3942, time 217.75ms, mfu 0.05%
iter 480: loss 2.2974, time 236.51ms, mfu 0.05%
iter 490: loss 2.4718, time 216.95ms, mfu 0.05%
step 500: train loss 2.4275, val loss 2.3106
saving checkpoint to out-war_and_peace
iter 500: loss 3.0761, time 28645.82ms, mfu 0.04%
iter 510: loss 2.2693, time 227.81ms, mfu 0.04%
iter 520: loss 2.2915, time 228.60ms, mfu 0.04%
iter 530: loss 2.4161, time 205.88ms, mfu 0.04%
iter 540: loss 2.2745, time 220.43ms, mfu 0.05%
iter 550: loss 2.1930, time 234.18ms, mfu 0.05%
iter 560: loss 2.4324, time 219.42ms, mfu 0.05%
iter 570: loss 2.3793, time 238.32ms, mfu 0.05%
iter 580: loss 2.3687, time 215.60ms, mfu 0.05%
iter 590: loss 2.2075, time 235.44ms, mfu 0.05%
iter 600: loss 2.2592, time 213.43ms, mfu 0.05%
iter 610: loss 2.5209, time 237.06ms, mfu 0.05%
iter 620: loss 2.3386, time 246.77ms, mfu 0.05%
iter 630: loss 2.2602, time 226.73ms, mfu 0.05%
iter 640: loss 2.4300, time 218.49ms, mfu 0.05%
iter 650: loss 2.2270, time 218.35ms, mfu 0.05%
iter 660: loss 2.2260, time 217.43ms, mfu 0.05%
iter 670: loss 2.1330, time 233.49ms, mfu 0.05%
iter 680: loss 2.6234, time 205.88ms, mfu 0.05%
iter 690: loss 2.1267, time 238.18ms, mfu 0.05%
iter 700: loss 2.8554, time 234.77ms, mfu 0.05%
iter 710: loss 2.1664, time 211.64ms, mfu 0.05%
iter 720: loss 2.1512, time 201.19ms, mfu 0.05%
iter 730: loss 2.1531, time 221.16ms, mfu 0.05%
iter 740: loss 2.6462, time 220.95ms, mfu 0.05%
step 750: train loss 2.2433, val loss 2.1620
saving checkpoint to out-war_and_peace
iter 750: loss 2.2329, time 28798.05ms, mfu 0.04%
iter 760: loss 2.1124, time 214.76ms, mfu 0.04%
iter 770: loss 2.5908, time 195.73ms, mfu 0.05%
iter 780: loss 2.1156, time 223.14ms, mfu 0.05%
iter 790: loss 2.1997, time 218.39ms, mfu 0.05%
iter 800: loss 2.2323, time 227.33ms, mfu 0.05%
iter 810: loss 2.0540, time 233.89ms, mfu 0.05%
iter 820: loss 2.0973, time 233.38ms, mfu 0.05%
iter 830: loss 2.0982, time 245.09ms, mfu 0.05%
iter 840: loss 2.1283, time 223.41ms, mfu 0.05%
iter 850: loss 2.3278, time 270.55ms, mfu 0.05%
iter 860: loss 2.3889, time 225.38ms, mfu 0.05%
iter 870: loss 2.2218, time 216.17ms, mfu 0.05%
iter 880: loss 1.8967, time 226.24ms, mfu 0.05%
iter 890: loss 2.3205, time 230.35ms, mfu 0.05%
iter 900: loss 2.1028, time 228.99ms, mfu 0.05%
iter 910: loss 2.4576, time 225.62ms, mfu 0.05%
iter 920: loss 2.1861, time 237.47ms, mfu 0.05%
iter 930: loss 2.2590, time 218.52ms, mfu 0.05%
iter 940: loss 2.1810, time 216.44ms, mfu 0.05%
iter 950: loss 1.9805, time 215.11ms, mfu 0.05%
iter 960: loss 1.9959, time 212.06ms, mfu 0.05%
iter 970: loss 2.0709, time 210.35ms, mfu 0.05%
iter 980: loss 2.0019, time 216.44ms, mfu 0.05%
iter 990: loss 2.3491, time 236.02ms, mfu 0.05%
step 1000: train loss 2.1255, val loss 2.0716
saving checkpoint to out-war_and_peace
iter 1000: loss 1.9553, time 28396.86ms, mfu 0.04%
iter 1010: loss 2.3408, time 216.86ms, mfu 0.04%
iter 1020: loss 2.1966, time 237.81ms, mfu 0.04%
iter 1030: loss 2.2138, time 231.20ms, mfu 0.04%
iter 1040: loss 1.8236, time 217.48ms, mfu 0.04%
iter 1050: loss 2.1485, time 212.86ms, mfu 0.05%
iter 1060: loss 2.0436, time 218.00ms, mfu 0.05%
iter 1070: loss 1.8717, time 222.19ms, mfu 0.05%
iter 1080: loss 2.0422, time 216.41ms, mfu 0.05%
iter 1090: loss 2.3231, time 211.54ms, mfu 0.05%
iter 1100: loss 2.0555, time 238.84ms, mfu 0.05%
iter 1110: loss 1.9036, time 218.65ms, mfu 0.05%
iter 1120: loss 2.4960, time 223.35ms, mfu 0.05%
iter 1130: loss 1.9559, time 212.31ms, mfu 0.05%
iter 1140: loss 1.9653, time 219.18ms, mfu 0.05%
iter 1150: loss 2.2264, time 230.27ms, mfu 0.05%
iter 1160: loss 1.9270, time 197.47ms, mfu 0.05%
iter 1170: loss 2.0145, time 218.11ms, mfu 0.05%
iter 1180: loss 1.8775, time 227.92ms, mfu 0.05%
iter 1190: loss 2.1213, time 237.66ms, mfu 0.05%
iter 1200: loss 1.9329, time 210.18ms, mfu 0.05%
iter 1210: loss 2.0661, time 217.26ms, mfu 0.05%
iter 1220: loss 2.5180, time 223.30ms, mfu 0.05%
iter 1230: loss 1.8723, time 232.98ms, mfu 0.05%
iter 1240: loss 1.9619, time 220.80ms, mfu 0.05%
step 1250: train loss 2.0338, val loss 1.9994
saving checkpoint to out-war_and_peace
iter 1250: loss 2.1549, time 28585.69ms, mfu 0.04%
iter 1260: loss 1.9190, time 224.50ms, mfu 0.04%
iter 1270: loss 1.7816, time 214.89ms, mfu 0.04%
iter 1280: loss 1.9413, time 238.56ms, mfu 0.04%
iter 1290: loss 2.1467, time 212.74ms, mfu 0.05%
iter 1300: loss 1.8960, time 227.73ms, mfu 0.05%
iter 1310: loss 1.9743, time 220.73ms, mfu 0.05%
iter 1320: loss 1.9260, time 239.49ms, mfu 0.05%
iter 1330: loss 2.0202, time 244.36ms, mfu 0.05%
iter 1340: loss 1.9498, time 211.47ms, mfu 0.05%
iter 1350: loss 1.9529, time 225.04ms, mfu 0.05%
iter 1360: loss 1.9179, time 225.93ms, mfu 0.05%
iter 1370: loss 1.9936, time 237.19ms, mfu 0.05%
iter 1380: loss 1.8441, time 225.42ms, mfu 0.05%
iter 1390: loss 2.0632, time 234.63ms, mfu 0.05%
iter 1400: loss 1.9296, time 193.36ms, mfu 0.05%
iter 1410: loss 1.8812, time 213.88ms, mfu 0.05%
iter 1420: loss 1.9650, time 232.51ms, mfu 0.05%
iter 1430: loss 1.7093, time 213.76ms, mfu 0.05%
iter 1440: loss 2.2844, time 212.25ms, mfu 0.05%
iter 1450: loss 2.1180, time 222.60ms, mfu 0.05%
iter 1460: loss 1.8823, time 222.61ms, mfu 0.05%
iter 1470: loss 2.0077, time 225.58ms, mfu 0.05%
iter 1480: loss 2.0135, time 216.12ms, mfu 0.05%
iter 1490: loss 1.8268, time 243.11ms, mfu 0.05%
step 1500: train loss 1.9367, val loss 1.9427
saving checkpoint to out-war_and_peace
iter 1500: loss 1.7395, time 28475.55ms, mfu 0.04%
iter 1510: loss 1.9860, time 219.67ms, mfu 0.04%
iter 1520: loss 1.9529, time 224.35ms, mfu 0.04%
iter 1530: loss 1.7298, time 220.74ms, mfu 0.04%
iter 1540: loss 2.0833, time 233.88ms, mfu 0.04%
iter 1550: loss 1.8793, time 219.04ms, mfu 0.05%
iter 1560: loss 1.9655, time 222.57ms, mfu 0.05%
iter 1570: loss 1.9910, time 248.08ms, mfu 0.05%
iter 1580: loss 1.7897, time 198.14ms, mfu 0.05%
iter 1590: loss 1.9966, time 244.94ms, mfu 0.05%
iter 1600: loss 2.0575, time 233.20ms, mfu 0.05%
iter 1610: loss 1.7116, time 206.75ms, mfu 0.05%
iter 1620: loss 1.8747, time 221.39ms, mfu 0.05%
iter 1630: loss 1.9407, time 216.95ms, mfu 0.05%
iter 1640: loss 1.6986, time 225.97ms, mfu 0.05%
iter 1650: loss 1.8650, time 210.80ms, mfu 0.05%
iter 1660: loss 1.8663, time 226.96ms, mfu 0.05%
iter 1670: loss 1.7291, time 228.92ms, mfu 0.05%
iter 1680: loss 1.7819, time 222.38ms, mfu 0.05%
iter 1690: loss 1.8175, time 213.03ms, mfu 0.05%
iter 1700: loss 2.1337, time 218.52ms, mfu 0.05%
iter 1710: loss 1.7693, time 228.68ms, mfu 0.05%
iter 1720: loss 2.0320, time 215.02ms, mfu 0.05%
iter 1730: loss 1.7573, time 225.93ms, mfu 0.05%
iter 1740: loss 1.8094, time 214.49ms, mfu 0.05%
step 1750: train loss 1.8836, val loss 1.9032
saving checkpoint to out-war_and_peace
iter 1750: loss 1.8030, time 28483.56ms, mfu 0.04%
iter 1760: loss 1.6865, time 216.28ms, mfu 0.04%
iter 1770: loss 1.8932, time 218.16ms, mfu 0.04%
iter 1780: loss 1.9340, time 220.09ms, mfu 0.05%
iter 1790: loss 1.7092, time 223.03ms, mfu 0.05%
iter 1800: loss 1.8057, time 229.63ms, mfu 0.05%
iter 1810: loss 1.9133, time 218.03ms, mfu 0.05%
iter 1820: loss 1.6890, time 221.64ms, mfu 0.05%
iter 1830: loss 1.8949, time 225.12ms, mfu 0.05%
iter 1840: loss 2.0252, time 249.27ms, mfu 0.05%
iter 1850: loss 2.0568, time 227.73ms, mfu 0.05%
iter 1860: loss 1.7059, time 222.73ms, mfu 0.05%
iter 1870: loss 1.7839, time 232.82ms, mfu 0.05%
iter 1880: loss 2.1448, time 228.58ms, mfu 0.05%
iter 1890: loss 1.6420, time 227.82ms, mfu 0.05%
iter 1900: loss 1.8919, time 223.49ms, mfu 0.05%
iter 1910: loss 2.2550, time 236.57ms, mfu 0.05%
iter 1920: loss 1.7573, time 212.39ms, mfu 0.05%
iter 1930: loss 2.0574, time 218.43ms, mfu 0.05%
iter 1940: loss 1.7589, time 215.34ms, mfu 0.05%
iter 1950: loss 1.8765, time 230.44ms, mfu 0.05%
iter 1960: loss 1.7787, time 217.54ms, mfu 0.05%
iter 1970: loss 1.9097, time 235.56ms, mfu 0.05%
iter 1980: loss 1.7850, time 211.67ms, mfu 0.05%
iter 1990: loss 2.0377, time 224.63ms, mfu 0.05%
step 2000: train loss 1.8669, val loss 1.8761
saving checkpoint to out-war_and_peace
iter 2000: loss 1.7385, time 28518.73ms, mfu 0.04%






















































Overriding config with config\train_war_and_peace.py:
out_dir = 'out-war_and_peace'
eval_interval = 250
eval_iters = 200
log_interval = 10

always_save_checkpoint = False
wandb_log = False

dataset = 'war_and_peace'
gradient_accumulation_steps = 1
batch_size = 12
block_size = 64

n_layer = 4
n_head = 4
n_embd = 128
dropout = 0.0

learning_rate = 1e-3
max_iters = 2000
lr_decay_iters = 2000
min_lr = 1e-4

device = 'cpu'
compile = False
warmup_iters = 100
tokens per iteration will be: 768
found vocab_size = 50257 (inside data\war_and_peace\meta.pkl)
Initializing a new model from scratch
number of parameters: 7.22M
D:\project_llm\nanoGPT\train.py:196: FutureWarning: `torch.cuda.amp.GradScaler(args...)` is deprecated. Please use `torch.amp.GradScaler('cuda', args...)` instead.
  scaler = torch.cuda.amp.GradScaler(enabled=(dtype == 'float16'))
D:\project_llm\nanogpt-env\Lib\site-packages\torch\cuda\amp\grad_scaler.py:31: UserWarning: torch.cuda.amp.GradScaler is enabled, but CUDA is not available.  Disabling.
  super().__init__(
num decayed parameter tensors: 18, with 7,227,520 parameters
num non-decayed parameter tensors: 9, with 1,152 parameters
using fused AdamW: False
step 0: train loss 10.8603, val loss 10.8652
iter 0: loss 10.8470, time 29051.75ms, mfu -100.00%
iter 10: loss 10.3646, time 233.33ms, mfu 0.05%
iter 20: loss 9.9555, time 260.73ms, mfu 0.05%
iter 30: loss 9.3677, time 224.40ms, mfu 0.05%
iter 40: loss 8.4677, time 224.58ms, mfu 0.05%
iter 50: loss 7.7179, time 229.15ms, mfu 0.05%
iter 60: loss 6.1390, time 227.98ms, mfu 0.05%
iter 70: loss 4.7814, time 216.75ms, mfu 0.05%
iter 80: loss 3.9126, time 216.54ms, mfu 0.05%
iter 90: loss 4.4901, time 216.03ms, mfu 0.05%
iter 100: loss 3.7379, time 223.50ms, mfu 0.05%
iter 110: loss 2.9798, time 227.96ms, mfu 0.05%
iter 120: loss 2.7803, time 220.81ms, mfu 0.05%
iter 130: loss 2.8112, time 212.72ms, mfu 0.05%
iter 140: loss 2.6139, time 228.53ms, mfu 0.05%
iter 150: loss 3.0481, time 224.13ms, mfu 0.05%
iter 160: loss 3.1641, time 258.88ms, mfu 0.05%
iter 170: loss 2.8365, time 226.78ms, mfu 0.05%
iter 180: loss 2.5750, time 216.14ms, mfu 0.05%
iter 190: loss 3.0220, time 240.27ms, mfu 0.05%
iter 200: loss 2.6040, time 229.80ms, mfu 0.05%
iter 210: loss 2.8426, time 202.89ms, mfu 0.05%
iter 220: loss 2.9011, time 233.68ms, mfu 0.05%
iter 230: loss 2.4730, time 216.10ms, mfu 0.05%
iter 240: loss 2.7323, time 246.30ms, mfu 0.05%
step 250: train loss 2.6112, val loss 2.4695
saving checkpoint to out-war_and_peace
iter 250: loss 2.4984, time 29621.77ms, mfu 0.04%
iter 260: loss 2.8793, time 221.13ms, mfu 0.04%
iter 270: loss 2.7152, time 238.00ms, mfu 0.04%
iter 280: loss 2.5264, time 255.80ms, mfu 0.04%
iter 290: loss 2.5582, time 234.55ms, mfu 0.04%
iter 300: loss 3.1337, time 261.50ms, mfu 0.04%
iter 310: loss 2.3789, time 238.75ms, mfu 0.04%
iter 320: loss 2.7299, time 229.72ms, mfu 0.04%
iter 330: loss 2.3797, time 213.78ms, mfu 0.04%
iter 340: loss 2.3662, time 235.98ms, mfu 0.04%
iter 350: loss 2.4372, time 246.37ms, mfu 0.04%
iter 360: loss 2.5371, time 214.87ms, mfu 0.05%
iter 370: loss 2.6301, time 237.15ms, mfu 0.05%
iter 380: loss 2.7405, time 245.15ms, mfu 0.04%
iter 390: loss 2.4056, time 264.61ms, mfu 0.04%
iter 400: loss 2.4609, time 252.66ms, mfu 0.04%
iter 410: loss 2.7631, time 258.47ms, mfu 0.04%
iter 420: loss 2.3889, time 239.57ms, mfu 0.04%
iter 430: loss 2.3606, time 220.59ms, mfu 0.04%
iter 440: loss 2.5806, time 204.42ms, mfu 0.05%
iter 450: loss 2.6876, time 232.13ms, mfu 0.05%
iter 460: loss 2.5670, time 232.10ms, mfu 0.05%
iter 470: loss 2.6079, time 241.67ms, mfu 0.05%
iter 480: loss 2.5651, time 233.27ms, mfu 0.05%
iter 490: loss 2.3917, time 222.50ms, mfu 0.05%
step 500: train loss 2.4305, val loss 2.3328
saving checkpoint to out-war_and_peace
iter 500: loss 2.2655, time 30185.84ms, mfu 0.04%
iter 510: loss 2.6733, time 260.77ms, mfu 0.04%
iter 520: loss 2.4706, time 216.62ms, mfu 0.04%
iter 530: loss 2.3201, time 235.95ms, mfu 0.04%
iter 540: loss 2.7138, time 205.00ms, mfu 0.04%
iter 550: loss 2.6340, time 227.32ms, mfu 0.04%
iter 560: loss 2.2383, time 240.11ms, mfu 0.04%
iter 570: loss 2.4191, time 210.69ms, mfu 0.04%
iter 580: loss 2.3821, time 232.02ms, mfu 0.04%
iter 590: loss 2.3292, time 210.14ms, mfu 0.05%
iter 600: loss 2.2995, time 246.07ms, mfu 0.05%
iter 610: loss 2.1571, time 227.35ms, mfu 0.05%
iter 620: loss 2.5672, time 229.00ms, mfu 0.05%
iter 630: loss 2.1830, time 205.33ms, mfu 0.05%
iter 640: loss 2.1927, time 223.18ms, mfu 0.05%
iter 650: loss 2.1887, time 246.94ms, mfu 0.05%
iter 660: loss 2.1929, time 244.36ms, mfu 0.05%
iter 670: loss 2.3575, time 224.52ms, mfu 0.05%
iter 680: loss 2.4569, time 223.95ms, mfu 0.05%
iter 690: loss 2.1991, time 199.50ms, mfu 0.05%
iter 700: loss 2.1811, time 226.20ms, mfu 0.05%
iter 710: loss 2.3580, time 229.86ms, mfu 0.05%
iter 720: loss 2.4140, time 222.17ms, mfu 0.05%
iter 730: loss 2.0952, time 204.45ms, mfu 0.05%
iter 740: loss 2.1218, time 229.54ms, mfu 0.05%
step 750: train loss 2.2732, val loss 2.1762
saving checkpoint to out-war_and_peace
iter 750: loss 2.0633, time 29655.37ms, mfu 0.04%
iter 760: loss 2.2741, time 247.67ms, mfu 0.04%
iter 770: loss 2.1315, time 218.25ms, mfu 0.04%
iter 780: loss 2.2895, time 228.37ms, mfu 0.04%
iter 790: loss 2.2802, time 223.46ms, mfu 0.04%
iter 800: loss 2.0526, time 215.98ms, mfu 0.04%
iter 810: loss 1.9445, time 209.60ms, mfu 0.05%
iter 820: loss 2.3263, time 223.49ms, mfu 0.05%
iter 830: loss 2.2120, time 238.11ms, mfu 0.05%
iter 840: loss 2.5928, time 229.19ms, mfu 0.05%
iter 850: loss 2.1238, time 226.96ms, mfu 0.05%
iter 860: loss 2.1628, time 226.13ms, mfu 0.05%
iter 870: loss 2.1684, time 231.07ms, mfu 0.05%
iter 880: loss 2.0833, time 219.02ms, mfu 0.05%
iter 890: loss 2.0826, time 245.37ms, mfu 0.05%
iter 900: loss 2.0617, time 243.37ms, mfu 0.05%
iter 910: loss 2.1021, time 238.52ms, mfu 0.05%
iter 920: loss 2.0903, time 235.20ms, mfu 0.05%
iter 930: loss 2.0718, time 235.90ms, mfu 0.05%
iter 940: loss 2.4701, time 239.96ms, mfu 0.05%
iter 950: loss 2.5347, time 249.42ms, mfu 0.05%
iter 960: loss 2.5680, time 246.51ms, mfu 0.05%
iter 970: loss 2.0278, time 230.02ms, mfu 0.05%
iter 980: loss 2.1219, time 237.54ms, mfu 0.05%
iter 990: loss 2.0891, time 226.38ms, mfu 0.05%
step 1000: train loss 2.1334, val loss 2.0811
saving checkpoint to out-war_and_peace
iter 1000: loss 2.3445, time 28493.27ms, mfu 0.04%
iter 1010: loss 2.1261, time 216.74ms, mfu 0.04%
iter 1020: loss 2.0088, time 225.35ms, mfu 0.04%
iter 1030: loss 2.3585, time 232.23ms, mfu 0.04%
iter 1040: loss 2.0164, time 220.40ms, mfu 0.04%
iter 1050: loss 2.0907, time 229.20ms, mfu 0.04%
iter 1060: loss 1.9121, time 240.28ms, mfu 0.04%
iter 1070: loss 2.0452, time 235.99ms, mfu 0.04%
iter 1080: loss 2.0150, time 210.41ms, mfu 0.04%
iter 1090: loss 2.1889, time 215.91ms, mfu 0.05%
iter 1100: loss 2.0475, time 213.53ms, mfu 0.05%
iter 1110: loss 2.0134, time 230.43ms, mfu 0.05%
iter 1120: loss 2.3127, time 221.66ms, mfu 0.05%
iter 1130: loss 2.0275, time 196.87ms, mfu 0.05%
iter 1140: loss 2.1496, time 235.65ms, mfu 0.05%
iter 1150: loss 2.1625, time 197.06ms, mfu 0.05%
iter 1160: loss 2.1305, time 232.04ms, mfu 0.05%
iter 1170: loss 2.2849, time 230.33ms, mfu 0.05%
iter 1180: loss 2.0216, time 212.37ms, mfu 0.05%
iter 1190: loss 2.1587, time 218.92ms, mfu 0.05%
iter 1200: loss 2.1839, time 231.44ms, mfu 0.05%
iter 1210: loss 1.9601, time 224.91ms, mfu 0.05%
iter 1220: loss 2.1036, time 211.01ms, mfu 0.05%
iter 1230: loss 1.9909, time 230.54ms, mfu 0.05%
iter 1240: loss 2.0024, time 237.72ms, mfu 0.05%
step 1250: train loss 2.0535, val loss 2.0071
saving checkpoint to out-war_and_peace
iter 1250: loss 1.8900, time 28519.17ms, mfu 0.04%
iter 1260: loss 2.3460, time 191.35ms, mfu 0.04%
iter 1270: loss 1.9440, time 226.64ms, mfu 0.04%
iter 1280: loss 1.9074, time 220.07ms, mfu 0.05%
iter 1290: loss 2.1844, time 235.63ms, mfu 0.05%
iter 1300: loss 2.0846, time 215.98ms, mfu 0.05%
iter 1310: loss 1.9394, time 245.34ms, mfu 0.05%
iter 1320: loss 1.9446, time 214.03ms, mfu 0.05%
iter 1330: loss 1.8626, time 213.06ms, mfu 0.05%
iter 1340: loss 2.3282, time 232.17ms, mfu 0.05%
iter 1350: loss 2.0298, time 239.16ms, mfu 0.05%
iter 1360: loss 1.8213, time 224.25ms, mfu 0.05%
iter 1370: loss 2.2329, time 225.13ms, mfu 0.05%
iter 1380: loss 1.8318, time 221.18ms, mfu 0.05%
iter 1390: loss 1.9287, time 213.21ms, mfu 0.05%
iter 1400: loss 1.8917, time 206.79ms, mfu 0.05%
iter 1410: loss 1.8398, time 238.49ms, mfu 0.05%
iter 1420: loss 2.0421, time 229.92ms, mfu 0.05%
iter 1430: loss 1.8463, time 232.79ms, mfu 0.05%
iter 1440: loss 1.7521, time 255.41ms, mfu 0.05%
iter 1450: loss 1.8560, time 228.84ms, mfu 0.05%
iter 1460: loss 2.1059, time 232.79ms, mfu 0.05%
iter 1470: loss 2.4140, time 219.08ms, mfu 0.05%
iter 1480: loss 1.9145, time 227.13ms, mfu 0.05%
iter 1490: loss 1.8878, time 204.98ms, mfu 0.05%
step 1500: train loss 1.9966, val loss 1.9538
saving checkpoint to out-war_and_peace
iter 1500: loss 2.2792, time 28299.29ms, mfu 0.04%
iter 1510: loss 2.0791, time 219.65ms, mfu 0.04%
iter 1520: loss 1.7698, time 219.35ms, mfu 0.04%
iter 1530: loss 2.1036, time 243.81ms, mfu 0.04%
iter 1540: loss 2.0626, time 224.05ms, mfu 0.04%
iter 1550: loss 1.7834, time 234.96ms, mfu 0.04%
iter 1560: loss 1.9349, time 223.85ms, mfu 0.04%
iter 1570: loss 1.9652, time 224.02ms, mfu 0.05%
iter 1580: loss 1.8239, time 228.17ms, mfu 0.05%
iter 1590: loss 1.9151, time 240.96ms, mfu 0.05%
iter 1600: loss 2.3535, time 219.94ms, mfu 0.05%
iter 1610: loss 1.9571, time 216.48ms, mfu 0.05%
iter 1620: loss 1.8974, time 203.35ms, mfu 0.05%
iter 1630: loss 1.8618, time 227.91ms, mfu 0.05%
iter 1640: loss 2.2001, time 222.31ms, mfu 0.05%
iter 1650: loss 2.1212, time 258.69ms, mfu 0.05%
iter 1660: loss 2.7104, time 217.62ms, mfu 0.05%
iter 1670: loss 1.8649, time 225.48ms, mfu 0.05%
iter 1680: loss 1.7098, time 217.43ms, mfu 0.05%
iter 1690: loss 1.8438, time 205.98ms, mfu 0.05%
iter 1700: loss 2.0706, time 236.86ms, mfu 0.05%
iter 1710: loss 1.7741, time 229.49ms, mfu 0.05%
iter 1720: loss 1.8421, time 212.60ms, mfu 0.05%
iter 1730: loss 1.8634, time 212.54ms, mfu 0.05%
iter 1740: loss 1.9077, time 216.28ms, mfu 0.05%
step 1750: train loss 1.9551, val loss 1.9104
saving checkpoint to out-war_and_peace
iter 1750: loss 1.7805, time 28592.42ms, mfu 0.04%
iter 1760: loss 1.9369, time 230.44ms, mfu 0.04%
iter 1770: loss 1.7856, time 217.15ms, mfu 0.04%
iter 1780: loss 1.8268, time 223.50ms, mfu 0.04%
iter 1790: loss 1.8187, time 229.90ms, mfu 0.04%
iter 1800: loss 1.8510, time 233.13ms, mfu 0.05%
iter 1810: loss 1.7890, time 199.10ms, mfu 0.05%
iter 1820: loss 1.7541, time 226.81ms, mfu 0.05%
iter 1830: loss 1.9017, time 245.42ms, mfu 0.05%
iter 1840: loss 1.7243, time 261.40ms, mfu 0.05%
iter 1850: loss 1.9383, time 224.49ms, mfu 0.05%
iter 1860: loss 1.6945, time 220.66ms, mfu 0.05%
iter 1870: loss 1.8534, time 241.44ms, mfu 0.05%
iter 1880: loss 1.8396, time 227.39ms, mfu 0.05%
iter 1890: loss 1.9281, time 227.57ms, mfu 0.05%
iter 1900: loss 1.7990, time 231.63ms, mfu 0.05%
iter 1910: loss 1.8822, time 226.03ms, mfu 0.05%
iter 1920: loss 1.9906, time 245.46ms, mfu 0.05%
iter 1930: loss 2.1683, time 227.55ms, mfu 0.05%
iter 1940: loss 1.9931, time 215.93ms, mfu 0.05%
iter 1950: loss 2.1257, time 241.82ms, mfu 0.05%
iter 1960: loss 1.7814, time 231.76ms, mfu 0.05%
iter 1970: loss 1.7683, time 225.62ms, mfu 0.05%
iter 1980: loss 2.2445, time 190.07ms, mfu 0.05%
iter 1990: loss 1.8658, time 240.00ms, mfu 0.05%
step 2000: train loss 1.9015, val loss 1.8758
saving checkpoint to out-war_and_peace
iter 2000: loss 2.0315, time 29230.14ms, mfu 0.04%