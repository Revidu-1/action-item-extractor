from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from agent import extract_actions
import json
import os

app = Flask(__name__, static_folder='static')
CORS(app)  # Enable CORS for frontend requests

@app.route('/')
def index():
    """Serve the frontend HTML file"""
    return send_from_directory('static', 'index.html')

@app.route('/api/process-transcript', methods=['POST'])
def process_transcript():
    """Process uploaded transcript and extract action items"""
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        # Read the transcript file - reset file pointer first
        file.seek(0)
        transcript = file.read().decode('utf-8')
        
        # Validate transcript is not empty
        if not transcript or not transcript.strip():
            return jsonify({'error': 'Transcript file is empty'}), 400
        
        # Log the uploaded transcript (first 500 chars for debugging)
        print(f"Uploaded file: {file.filename}")
        print(f"Uploaded transcript (first 500 chars): {transcript[:500]}")
        print(f"Transcript length: {len(transcript)} characters")
        
        # Extract actions using the agent
        response = extract_actions(transcript)
        
        # Parse the JSON response
        output_text = response.output_text
        
        # Debug logging
        print(f"Raw response from agent: {output_text[:200]}...")  # First 200 chars
        
        # Try to extract JSON from the response
        json_str = output_text.strip()
        
        # Remove markdown code blocks if present
        if "```json" in output_text:
            json_start = output_text.find("```json") + 7
            json_end = output_text.find("```", json_start)
            if json_end > json_start:
                json_str = output_text[json_start:json_end].strip()
        elif "```" in output_text:
            json_start = output_text.find("```") + 3
            json_end = output_text.find("```", json_start)
            if json_end > json_start:
                json_str = output_text[json_start:json_end].strip()
        
        # Try to find JSON object in the string if not already extracted
        if not json_str.startswith('{') and not json_str.startswith('['):
            # Try to find JSON object in the text
            start_idx = output_text.find('{')
            if start_idx != -1:
                # Find matching closing brace
                brace_count = 0
                for i in range(start_idx, len(output_text)):
                    if output_text[i] == '{':
                        brace_count += 1
                    elif output_text[i] == '}':
                        brace_count -= 1
                        if brace_count == 0:
                            json_str = output_text[start_idx:i+1]
                            break
        
        print(f"Extracted JSON string: {json_str[:200]}...")  # First 200 chars
        
        # Parse JSON
        try:
            actions_data = json.loads(json_str)
            print(f"Parsed JSON successfully: {actions_data}")
            
            # Ensure we have the expected structure
            if isinstance(actions_data, dict):
                actions = actions_data.get('actions', [])
            elif isinstance(actions_data, list):
                # If it's directly a list of actions
                actions = actions_data
                actions_data = {'actions': actions}
            else:
                return jsonify({
                    'success': False,
                    'error': f'Unexpected data structure: {type(actions_data)}',
                    'raw_response': output_text
                }), 500
            
            # Validate actions structure
            if not isinstance(actions, list):
                return jsonify({
                    'success': False,
                    'error': f'Actions is not a list: {type(actions)}',
                    'raw_response': output_text,
                    'parsed_data': actions_data
                }), 500
            
            return jsonify({
                'success': True,
                'data': actions_data,
                'actions': actions
            })
        except json.JSONDecodeError as e:
            print(f"JSON decode error: {e}")
            print(f"Failed to parse: {json_str}")
            return jsonify({
                'success': False,
                'error': f'Failed to parse JSON: {str(e)}',
                'raw_response': output_text[:500],  # First 500 chars only
                'extracted_json': json_str[:500]
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    # Create static directory if it doesn't exist
    os.makedirs('static', exist_ok=True)
    app.run(debug=True, port=5000)

