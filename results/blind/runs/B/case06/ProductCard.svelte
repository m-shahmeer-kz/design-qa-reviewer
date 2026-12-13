<script>
  import { createEventDispatcher } from "svelte";

  export let product;
  export let saved = false;

  const dispatch = createEventDispatcher();
  const formatPrice = (cents) =>
    new Intl.NumberFormat("it-IT", { style: "currency", currency: "EUR" }).format(cents / 100);
</script>

<article class="card">
  <div class="media">
    <img src={product.image} alt={product.name} class="thumb" loading="lazy" />
    <button
      class="wish"
      type="button"
      aria-label={`Save ${product.name}`}
      aria-pressed={saved}
      on:click={() => dispatch("toggleSave", product.id)}>
      <svg aria-hidden="true" viewBox="0 0 24 24" width="20" height="20" fill={saved ? "currentColor" : "none"} stroke="currentColor" stroke-width="2">
        <path d="M12 21s-7-4.4-9.3-9A5.2 5.2 0 0 1 12 6.6 5.2 5.2 0 0 1 21.3 12C19 16.6 12 21 12 21Z" />
      </svg>
    </button>
  </div>

  <div class="body">
    <p class="vendor">{product.vendor}</p>
    <h3 class="name">
      <a href={`/products/${product.slug}`}>{product.name}</a>
    </h3>

    <div class="rating">
      <span aria-hidden="true">★★★★☆</span>
      <span class="sr-only">Rated {product.rating} out of 5</span>
      <span class="count">({product.reviews})</span>
    </div>

    <p class="prices">
      {#if product.salePrice}
        <span class="sale">{formatPrice(product.salePrice)}</span>
        <s class="was">{formatPrice(product.price)}</s>
      {:else}
        <span>{formatPrice(product.price)}</span>
      {/if}
    </p>

    <div class="actions">
      <button class="add" type="button" on:click={() => dispatch("add", product.id)}>
        Add to cart
      </button>
      <a class="more" href={`/products/${product.slug}#details`}>More<span class="sr-only"> details about {product.name}</span></a>
    </div>
  </div>
</article>

<style>
  .card {
    display: flex;
    flex-direction: column;
    background: var(--color-card);
    border: 1px solid var(--color-line);
    border-radius: 12px;
    overflow: hidden;
  }
  .media {
    position: relative;
  }
  .thumb {
    display: block;
    width: 100%;
    aspect-ratio: 4 / 3;
    object-fit: cover;
  }
  .wish {
    position: absolute;
    top: var(--space-2);
    right: var(--space-2);
    padding: var(--space-2);
    border: 0;
    border-radius: 999px;
    background: var(--color-card);
    color: var(--color-ink);
    cursor: pointer;
  }
  .body {
    padding: var(--space-4);
  }
  .vendor {
    margin: 0;
    font-size: var(--text-xs);
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--color-ink-muted);
  }
  .name {
    margin: var(--space-1) 0 var(--space-2);
    font-size: var(--text-lg);
  }
  .name a {
    color: inherit;
    text-decoration: none;
  }
  .rating {
    font-size: var(--text-sm);
    color: var(--color-ink);
  }
  .count {
    color: var(--color-ink-muted);
  }
  .prices {
    margin: var(--space-2) 0 var(--space-4);
    font-weight: 600;
  }
  .sale {
    color: var(--color-sale);
    margin-right: var(--space-2);
  }
  .was {
    color: var(--color-ink-muted);
    font-weight: 400;
  }
  .actions {
    display: flex;
    align-items: center;
    justify-content: space-between;
  }
  .add {
    padding: var(--space-2) var(--space-4);
    border: 0;
    border-radius: 8px;
    background: var(--color-brand);
    color: var(--color-card);
    font-weight: 600;
    cursor: pointer;
  }
  .more {
    font-size: var(--text-sm);
    color: var(--color-brand);
  }
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip: rect(0 0 0 0);
    white-space: nowrap;
  }
</style>
