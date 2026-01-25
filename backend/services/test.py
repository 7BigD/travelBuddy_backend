import asyncio
import os
import sys

# Add the project root directory to sys.path to allow importing backend as a package
# This is necessary because gemini_service.py uses relative imports (from ..config)
current_dir = os.path.dirname(os.path.abspath(__file__)) # .../backend/services
backend_dir = os.path.dirname(current_dir) # .../backend
project_root = os.path.dirname(backend_dir) # .../travelBuddy_backend

if project_root not in sys.path:
    sys.path.insert(0, project_root)

try:
    from backend.services.gemini_service import GeminiService
except ImportError:
    # Fallback: try adding backend_dir to path and import services.gemini_service
    # This might fail with relative imports if not run as a module
    if backend_dir not in sys.path:
        sys.path.insert(0, backend_dir)
    from services.gemini_service import GeminiService

async def main():
    print("Initializing Gemini Service...")
    try:
        service = GeminiService()
        
        prompt = "Hello, Gemini!"
        print(f"Sending prompt: '{prompt}'")
        
        response = await service.generate_content(prompt)
        
        print("\n--- Response from Gemini ---")
        if response:
            print(response)
        else:
            print("No response received (None returned).")
        print("----------------------------\n")
        
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
