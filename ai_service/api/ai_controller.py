from flask import Blueprint, jsonify, request

from ai_service.posture_detection.angles_calculation import calculate_joint_angle
from ai_service.posture_detection.mediapipe_pose import MediaPipePoseService
from ai_service.posture_detection.validation_rules import validate_posture
from ai_service.video_processing.frame_extraction import extract_frame_metadata
from ai_service.video_processing.opencv_capture import OpenCVCaptureService

ai_blueprint = Blueprint("ai_service", __name__)

pose_service = MediaPipePoseService()
capture_service = OpenCVCaptureService()


@ai_blueprint.get("/health")
def healthcheck():
    return jsonify(
        {
            "status": "ok",
            "service": "ai-service",
            "capabilities": ["posture-detection", "frame-analysis", "feedback-generation"]
        }
    )


@ai_blueprint.get("/capture/status")
def capture_status():
    return jsonify(capture_service.capture_from_source())


@ai_blueprint.post("/analyze")
def analyze_frame():
    payload = request.get_json(silent=True) or {}
    frame_data = payload.get("frame_data", "")
    angle_min = float(payload.get("angle_min", 80))
    angle_max = float(payload.get("angle_max", 110))

    landmarks_result = pose_service.detect_landmarks(frame_data)
    angle = calculate_joint_angle(landmarks_result["landmarks"])
    validation = validate_posture(angle, angle_min, angle_max)
    frame_metadata = extract_frame_metadata(frame_data)

    return jsonify(
        {
            "message": "Analisis completado correctamente.",
            "data": {
                "frame": frame_metadata,
                "landmarks": landmarks_result,
                "angle": angle,
                "validation": validation
            }
        }
    )
