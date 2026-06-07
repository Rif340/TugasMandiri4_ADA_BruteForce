import time

def brute_force_password(target, tahun, delay=0):
    coba_ke = 0
    found = False
    
    for bulan in range(1, 13):
        for hari in range(1, 32):
            if bulan == 2 and hari > 29:
                continue
            if bulan in [4, 6, 9, 11] and hari > 30:
                continue
            
            password = f"{hari:02d}{bulan:02d}{tahun}"
            coba_ke += 1
            
            if password == target:
                found = True
                yield {"status": "BERHASIL", "coba_ke": coba_ke, "password": password, "message": f"Password ditemukan pada percobaan ke-{coba_ke}: {password}"}
                break
            else:
                yield {"status": "GAGAL", "coba_ke": coba_ke, "password": password, "message": f"Mencoba password: {password} -> GAGAL"}
                if delay > 0:
                    time.sleep(delay)
        
        if found:
            break
            
    if not found:
        yield {"status": "TIDAK DITEMUKAN", "coba_ke": coba_ke, "password": None, "message": "Password tidak ditemukan dalam rentang yang dicoba."}
