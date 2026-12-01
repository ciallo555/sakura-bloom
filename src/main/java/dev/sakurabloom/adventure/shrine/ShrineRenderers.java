package dev.sakurabloom.adventure.shrine;

import com.mojang.blaze3d.vertex.PoseStack;
import dev.sakurabloom.SakuraBloom;
import dev.sakurabloom.adventure.client.SpiritRenderer;
import net.minecraft.client.model.geom.ModelLayerLocation;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.client.renderer.entity.MobRenderer;
import net.minecraft.resources.ResourceLocation;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

@EventBusSubscriber(modid=SakuraBloom.ID, value=Dist.CLIENT)
public final class ShrineRenderers {
    private static final ModelLayerLocation MAIDEN = new ModelLayerLocation(SakuraBloom.id("shrine_maiden"),"main");
    @SubscribeEvent public static void layers(EntityRenderersEvent.RegisterLayerDefinitions event) {
        event.registerLayerDefinition(MAIDEN, MaidenModel::layer);
        for (String id : new String[]{"dusk_fox","ink_wolf","gloom_hare"}) SpiritRenderer.registerLayer(event,id);
    }
    @SubscribeEvent public static void renderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ShrineAdventure.FOX.get(),ctx -> beast(ctx,"dusk_fox",.67F,.35F));
        event.registerEntityRenderer(ShrineAdventure.WOLF.get(),ctx -> beast(ctx,"ink_wolf",.68F,.40F));
        event.registerEntityRenderer(ShrineAdventure.HARE.get(),ctx -> beast(ctx,"gloom_hare",.61F,.23F));
        event.registerEntityRenderer(ShrineAdventure.MAIDEN.get(),ctx -> new MobRenderer<ShrineMaiden,MaidenModel>(ctx,new MaidenModel(ctx.bakeLayer(MAIDEN)),.45F) {
            @Override protected void scale(ShrineMaiden entity, PoseStack pose, float frame) { pose.scale(.5F,.5F,.5F); }
            @Override public ResourceLocation getTextureLocation(ShrineMaiden entity) { return MaidenModel.SKIN; }
        });
    }

    private static SpiritRenderer<Yokai> beast(EntityRendererProvider.Context ctx,String name,float scale,float shadow) {
        var model = new YokaiModel(ctx.bakeLayer(SpiritRenderer.layer(name)));
        return new SpiritRenderer<>(ctx,model,name,scale,shadow);
    }
}
