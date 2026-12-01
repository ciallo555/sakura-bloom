package dev.sakurabloom.adventure.client;

import com.google.gson.JsonArray;
import com.google.gson.JsonObject;
import com.google.gson.JsonParser;
import net.minecraft.client.Minecraft;
import net.minecraft.client.model.geom.PartPose;
import net.minecraft.client.model.geom.builders.CubeListBuilder;
import net.minecraft.client.model.geom.builders.CubeDeformation;
import net.minecraft.client.model.geom.builders.LayerDefinition;
import net.minecraft.client.model.geom.builders.MeshDefinition;
import net.minecraft.client.model.geom.builders.PartDefinition;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.Mth;
import java.io.IOException;
import java.io.UncheckedIOException;
import java.util.HashMap;

/** Bakes the box-UV geometry shared by spirit models and the keeper's YSM pack. */
public final class BoxGeometry {
    private BoxGeometry() {}

    private record Pivot(float x, float y, float z) {
        private static final Pivot ZERO = new Pivot(0,0,0);
        static Pivot read(JsonArray a) {
            return a == null ? ZERO : new Pivot(a.get(0).getAsFloat(), a.get(1).getAsFloat(), a.get(2).getAsFloat());
        }
    }

    public static LayerDefinition bake(ResourceLocation resource) {
        try (var reader = Minecraft.getInstance().getResourceManager().openAsReader(resource)) {
            JsonObject geometry = JsonParser.parseReader(reader).getAsJsonObject()
                .getAsJsonArray("minecraft:geometry").get(0).getAsJsonObject();
            var mesh = new MeshDefinition();
            var parts = new HashMap<String, PartDefinition>();
            var pivots = new HashMap<String, Pivot>();
            for (var entry : geometry.getAsJsonArray("bones")) {
                var node = entry.getAsJsonObject();
                String name = node.get("name").getAsString();
                String parent = node.has("parent") ? node.get("parent").getAsString() : "";
                Pivot pivot = Pivot.read(node.getAsJsonArray("pivot"));
                Pivot rotation = Pivot.read(node.getAsJsonArray("rotation"));
                var cubes = CubeListBuilder.create();
                if (node.has("cubes")) {
                    for (var element : node.getAsJsonArray("cubes")) {
                        addCube(cubes, element.getAsJsonObject(), pivot);
                    }
                }
                Pivot base = pivots.getOrDefault(parent, new Pivot(0,24,0));
                var pose = PartPose.offsetAndRotation(pivot.x-base.x, base.y-pivot.y, pivot.z-base.z,
                    -rotation.x*Mth.DEG_TO_RAD, rotation.y*Mth.DEG_TO_RAD, -rotation.z*Mth.DEG_TO_RAD);
                parts.put(name, parts.getOrDefault(parent, mesh.getRoot()).addOrReplaceChild(name, cubes, pose));
                pivots.put(name,pivot);
            }
            var description = geometry.getAsJsonObject("description");
            return LayerDefinition.create(mesh,description.get("texture_width").getAsInt(),description.get("texture_height").getAsInt());
        } catch (IOException ex) {
            throw new UncheckedIOException("Unable to bake " + resource, ex);
        }
    }

    private static void addCube(CubeListBuilder cubes, JsonObject cube, Pivot pivot) {
        Pivot pos = Pivot.read(cube.getAsJsonArray("origin"));
        Pivot size = Pivot.read(cube.getAsJsonArray("size"));
        float x = pos.x - pivot.x, y = pivot.y - pos.y - size.y, z = pos.z - pivot.z;
        var mapping = cube.get("uv");
        if (mapping.isJsonArray()) {
            var uv = mapping.getAsJsonArray();
            cubes.texOffs(uv.get(0).getAsInt(), uv.get(1).getAsInt()).addBox(x, y, z, size.x, size.y, size.z);
            return;
        }
        var north = mapping.getAsJsonObject().getAsJsonObject("north");
        var uv = north.getAsJsonArray("uv");
        var front = north.getAsJsonArray("uv_size");
        int width = front.get(0).getAsInt(), height = front.get(1).getAsInt();
        int depth = mapping.getAsJsonObject().getAsJsonObject("east").getAsJsonArray("uv_size").get(0).getAsInt();
        // The texture net is measured in texels. Shrink its mesh symmetrically onto the physical cube.
        float dx = (size.x - width) / 2, dy = (size.y - height) / 2, dz = (size.z - depth) / 2;
        cubes.texOffs(uv.get(0).getAsInt() - depth, uv.get(1).getAsInt() - depth)
            .addBox(x + dx, y + dy, z + dz, width, height, depth, new CubeDeformation(dx, dy, dz));
    }

}
