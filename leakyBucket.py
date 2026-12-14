import random, time

packets = [random.randrange(10, 60, 10) for _ in range(10)]
print(*(f"packet[{i}]:{p} bytes" for i, p in enumerate(packets)), sep="\n")
o_rate, b_size, rem = int(input("\nOutput rate: ")), int(input("Bucket Size: ")), 0

for p in packets:
    if p + rem > b_size:
        print(f"\nPacket ({p}B) REJECTED ({'Exceeds capacity' if p > b_size else 'Bucket full'})")
        continue
    rem += p
    p_time = random.randrange(10, 40, 10)
    print(f"\nIncoming: {p}B | Remaining: {rem}B | Time: {p_time} units")
    for clk in range(10, p_time + 1, 10):
        time.sleep(1)
        print(f"Transmitted {op}B ---- Remaining: {(rem := rem - op)}" if (op := min(rem, o_rate)) else f"Time left: {p_time - clk} units | No packets to transmit!!")