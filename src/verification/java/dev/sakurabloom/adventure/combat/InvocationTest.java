package dev.sakurabloom.adventure.combat;

import dev.sakurabloom.SakuraBloom;
import net.minecraft.core.BlockPos;
import net.minecraft.gametest.framework.GameTest;
import net.minecraft.gametest.framework.GameTestHelper;
import net.minecraft.nbt.CompoundTag;
import net.neoforged.neoforge.gametest.GameTestHolder;
import net.neoforged.neoforge.gametest.PrefixGameTestTemplate;

@GameTestHolder(SakuraBloom.ID)
@PrefixGameTestTemplate(false)
public final class InvocationTest {
    @GameTest(template = "clearing", timeoutTicks = 100)
    public static void invocationSurvivesReload(GameTestHelper test) {
        var level = test.getLevel();
        var pos = test.absolutePos(new BlockPos(2, 1, 2));
        var type = Sanctum.MOONLIT.guardian.get();
        var boss = type.create(level);
        boss.moveTo(pos.getX()+.5, pos.getY()+1, pos.getZ()+.5, 0, 0);
        boss.beginInvocation(pos);
        test.assertTrue(boss.isNoAi() && boss.isInvisible() && boss.isInvulnerable(), "Guardian active during invocation");
        // An unloaded mid-ritual boss has to finish once, without consuming another seal.
        for (int i = 0; i < 19; i++) boss.tick();
        var data = boss.saveWithoutId(new CompoundTag());
        test.assertTrue(data.getInt("InvocationTicks") == Invocation.DURATION - 19, "Lost ritual time");
        var restored = type.create(level);
        restored.load(data);
        for (int i = 19; i < Invocation.DURATION - 1; i++) restored.tick();
        test.assertTrue(restored.isInvisible() && restored.isNoAi(), "Guardian appeared early after reload");
        restored.tick();
        test.assertFalse(restored.isInvisible() || restored.isNoAi() || restored.isInvulnerable(), "Guardian did not become vulnerable");
        test.succeed();
    }
}
