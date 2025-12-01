import bpy

bpy.data.objects.remove(bpy.data.objects.get("Cube"), do_unlink=True)

bpy.ops.object.text_add(location=(0, 0, 0))
text_obj = bpy.context.object
text_obj.name = "CaptionText"
text_obj.data.body = "Hello world!"

text_obj.data.size = 0.6
text_obj.data.extrude = 0.05
text_obj.data.align_x = "CENTER"
text_obj.data.align_y = "CENTER"

bpy.context.scene.frame_set(1)
text_obj.location = (-4.0, 0.0, 1.0)
text_obj.keyframe_insert(data_path="location", frame=1)

bpy.context.scene.frame_set(40)
text_obj.location = (0.0, 0.0, 1.0)
text_obj.keyframe_insert(data_path="location", frame=40)

bpy.context.scene.render.engine = "BLENDER_EEVEE"
bpy.context.scene.render.resolution_x = 1920
bpy.context.scene.render.resolution_y = 1080
bpy.context.scene.render.resolution_percentage = 100
bpy.context.scene.render.fps = 24
bpy.context.scene.frame_start = 1
bpy.context.scene.frame_end = 60

bpy.context.scene.render.image_settings.file_format = "FFMPEG"
bpy.context.scene.render.ffmpeg.format = "MPEG4"  # container
bpy.context.scene.render.ffmpeg.codec = "H264"
bpy.context.scene.render.ffmpeg.constant_rate_factor = "HIGH"
bpy.context.scene.render.ffmpeg.gopsize = 12
bpy.context.scene.render.ffmpeg.audio_codec = "AAC"
bpy.context.scene.render.filepath = "//render.mp4"

bpy.ops.render.render(animation=True)
