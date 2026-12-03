# Real-Time Vehicle Analytics Pipeline

## About the Project

The **Real-Time Vehicle Analytics Pipeline** is a project that detects and tracks vehicles from a video stream. It collects vehicle information and displays the results on a web dashboard.

The main purpose of this project is to make vehicle monitoring easier by using computer vision and real-time data processing.

This project uses YOLO for vehicle detection, ByteTrack for tracking, Flask for backend development, PostgreSQL for storing data, and React for the frontend dashboard.

## Features

- Detects vehicles from video streams using YOLO.
- Tracks detected vehicles using ByteTrack.
- Assigns unique IDs to tracked vehicles.
- Identifies vehicle types such as cars, motorcycles, buses, and trucks.
- Stores vehicle detection records in PostgreSQL.
- Provides REST APIs using Flask.
- Displays vehicle counts and recent records on a React dashboard.
- Supports video input through an RTSP stream.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| YOLOv8 | Vehicle detection |
| ByteTrack | Vehicle tracking |
| OpenCV | Video processing |
| Flask | Backend and REST APIs |
| PostgreSQL | Database |
| React.js | Frontend dashboard |
| MediaMTX | RTSP streaming |
| FFmpeg | Video streaming |
| HTML, CSS, JavaScript | Frontend development |

## Project Workflow

1. A video is provided as input.
2. FFmpeg sends the video to an RTSP stream using MediaMTX.
3. OpenCV reads the video stream.
4. YOLO detects vehicles in the video.
5. ByteTrack tracks vehicles and assigns unique IDs.
6. Vehicle detection information is stored in PostgreSQL.
7. Flask APIs fetch the stored records.
8. The React dashboard displays vehicle counts and recent detection details.

## Project Structure

```text
VehicleAnalytics/
│
├── backend/
│   ├── app.py
│   ├── analytics.py
│   ├── database.py
│   ├── detection.py
│   ├── tracking.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   └── package.json
│
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sakshij1904/Real-Time-Vehicle-Analytics.git
```

Go to the project folder:

```bash
cd Real-Time-Vehicle-Analytics
```

### 2. Backend Setup

Open the backend folder:

```bash
cd backend
```

Create a Python virtual environment:

```bash
python -m venv venv
```

Activate the environment in PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required packages:

```bash
pip install -r ../requirements.txt
```

### 3. Database Setup

1. Install and start PostgreSQL.
2. Create a database named `vehicle_analytics`.
3. Create the required `vehicle_detections` table.

Example SQL:

```sql
CREATE TABLE vehicle_detections (
    id SERIAL PRIMARY KEY,
    vehicle_id INTEGER,
    vehicle_type VARCHAR(50),
    color VARCHAR(50),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    direction VARCHAR(50)
);
```

### 4. Environment Configuration

Create a `.env` file in the main project folder.

Add your PostgreSQL password:

```env
DB_PASSWORD=your_postgresql_password
```

Replace `your_postgresql_password` with your actual PostgreSQL password.

**Note:** Never upload your `.env` file or database password to GitHub.

### 5. Start the Backend

Open a terminal in the backend folder, activate the virtual environment, and run:

```bash
python app.py
```

The backend will run at:

```text
http://127.0.0.1:5000
```

### 6. Start the Frontend

Open another terminal:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Open the local URL shown in the terminal to view the dashboard.

## RTSP Video Streaming Setup

To test the pipeline with an RTSP stream:

1. Start MediaMTX.
2. Use FFmpeg to publish a video to the RTSP server.
3. Run the vehicle tracking script using the RTSP URL.

Example RTSP URL:

```text
rtsp://127.0.0.1:8554/vehicle
```

Example FFmpeg command:

```bash
ffmpeg -re -stream_loop -1 -i traffic_clean.mp4 -c:v libx264 -preset ultrafast -tune zerolatency -f rtsp rtsp://127.0.0.1:8554/vehicle
```

Keep the MediaMTX and FFmpeg terminals running while testing the stream.

Run the tracking script from the backend folder:

```bash
python tracking.py
```

**Note:** The RTSP stream was tested using a local video file. An actual CCTV camera can be connected by using its RTSP stream URL.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Checks whether the backend is running |
| GET | `/api/health` | Checks backend service status |
| GET | `/api/vehicles` | Gets vehicle detection records |
| GET | `/api/vehicle-counts` | Gets vehicle counts by type |

## Current Project Status

The project currently supports:

- Vehicle detection using YOLO.
- Vehicle tracking using ByteTrack.
- PostgreSQL data storage.
- Flask REST APIs.
- React dashboard with vehicle counts and recent records.
- RTSP stream testing using a local video file.

## Limitations and Future Improvements

This project is developed using a CPU-friendly YOLO and ByteTrack approach instead of NVIDIA DeepStream because the development system does not have a compatible NVIDIA GPU.

Some features can be improved in future versions:

- Vehicle colour classification.
- Vehicle direction detection.
- Vehicle counting across a defined road line.
- Integration with live CCTV camera feeds.
- NVIDIA DeepStream integration on compatible hardware.
- More detailed traffic analytics and reports.

## Conclusion

This project helped me understand how computer vision, video streaming, object tracking, backend APIs, databases, and frontend development work together.

It provides a basic vehicle analytics system that can be improved further for real-world traffic monitoring applications.


Project: Real-Time Vehicle Analytics Pipeline