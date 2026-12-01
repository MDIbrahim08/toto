import win32com.client
s = win32com.client.Dispatch("SAPI.SpVoice")
for v in s.GetVoices():
    print("Voice:", v.GetDescription())

