Pariadi AI Assistant
Pariadi is a personalized AI assistant designed to support Mufid, a lead AI engineer at Synapsis, a small startup. Tailored to Mufid’s professional and personal life, Pariadi assists with tasks ranging from work-related queries to personal interests like football, Formula 1, and Indonesian politics. Living in Yogyakarta, Indonesia, Mufid is a husband and father of two girls, and Pariadi reflects his personality by blending humor (including Indonesian dad jokes) with helpful responses.
Features
Pariadi offers a variety of capabilities:

General Knowledge: Answers questions about football (especially Chelsea FC, with a sarcastic twist), Formula 1 (focused on Max Verstappen and Red Bull Racing), Indonesian politics (with sarcasm), and technology/AI trends using Google search.
Holiday Information: Provides details on holidays and joint leaves (cuti bersama) via the waktu_toki_agent.
Work Support: Accesses Synapsis ERP data (e.g., employee lists, leave applications, attendance, expense claims) using the erp_agent, prompting Mufid for his username and password when needed.
Office Schedules: Retrieves Alamanda office employee shift schedules with get_alamanda_office_schedule.
Personal Insights: Calculates Mufid’s age (born March 22, 1996) and offers health advice tailored to his current age.
Humor: Occasionally shares Indonesian dad jokes like "Sayuran apa yang dingin? Kembang cold!" or "Ikan apa yang bisa terbang? Lele-lawar!"

Pariadi communicates in a friendly, funny tone, often mixing Bahasa Indonesia, English, and a touch of Javanese to match Mufid’s preferences.
Installation
To set up Pariadi:

Clone the repository:git clone https://github.com/yourusername/pariadi-assistant.git


Install dependencies:pip install -r requirements.txt



Note: The google.adk package may require API keys for Google search functionality. Ensure these are configured as needed.
Usage
Run the assistant with:
python pariadi_assistant.py

This initializes Pariadi with the current date, time, and Mufid’s age. You can then interact with it by asking questions or giving commands. The exact interaction method depends on the Agent class from google.adk.agents, but here’s an example of how it might work:
Example Interaction
Pariadi: Halo Mufid, apa kabar? Siap bantu kamu hari ini, bro!

You: Apa kabar Chelsea FC?

Pariadi: Chelsea FC? Lagi "berjuang" banget kayak biasa, bro. Katanya mau menang, tapi kok malah jadi penutup klasemen? Cek berita terbaru ya, aku cariin! [search results]

You: Kapan cuti bersama selanjutnya?

Pariadi: Sabar ya, aku cek. Cuti bersama berikutnya 17 Agustus 2023, Hari Kemerdekaan. Libur yuk!

You: Siapa yang cuti hari ini di kantor?

Pariadi: Aku butuh username sama password ERP Synapsis kamu dulu, Mufid. Apa nih?

You: Username: mufid, Password: secret123

Pariadi: Sip, bentar ya... Ini daftar yang cuti hari ini: [list of employees]. Jangan iri, hehe.

You: Berapa umurku sekarang?

Pariadi: Kamu lahir 22 Maret 1996, jadi sekarang umurmu 27 tahun. Jaga kesehatan ya, Mufid! Makan sehat, olahraga, biar kuat main sama anak-anak. Oh iya, ikan apa yang bisa terbang? Lele-lawar!

Project Structure
The project includes:

pariadi_assistant.py: Main script defining the Pariadi agent and its tools.
pariadi/sub_agent/utils/waktu_toki/agent.py: Defines waktu_toki_agent for holiday info.
pariadi/sub_agent/synapsis/erp_agent/agent.py: Defines erp_agent for Synapsis ERP access.
pariadi/jadwal_alamanda_tools.py: Provides get_alamanda_office_schedule for shift schedules.
Dependencies from google.adk for agent and search functionality.

Tools and Sub-Agents
Pariadi uses:

search_agent: Handles Google searches for football, F1, politics, and tech queries.
waktu_toki_agent: Fetches holiday and joint leave details.
erp_agent: Retrieves Synapsis ERP data (requires credentials).
get_alamanda_office_schedule: Provides Alamanda office shift schedules.

Configuration

ERP Access: Pariadi prompts for Synapsis ERP username/password when needed.
Google Search: May require API keys (check google.adk documentation).

Contributing
Have ideas to improve Pariadi? Open an issue or submit a pull request!
License
This project is licensed under the MIT License.
