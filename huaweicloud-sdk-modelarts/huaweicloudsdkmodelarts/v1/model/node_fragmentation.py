# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodeFragmentation:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'total_nodes': 'int',
        'partially_allocated_nodes': 'int',
        'idle_nodes': 'int',
        'fully_allocated_nodes': 'int',
        'total_cards': 'str',
        'used_cards': 'str',
        'fragment_cards': 'str',
        'idle_node_cards': 'str',
        'node_pool': 'str'
    }

    attribute_map = {
        'total_nodes': 'totalNodes',
        'partially_allocated_nodes': 'partiallyAllocatedNodes',
        'idle_nodes': 'idleNodes',
        'fully_allocated_nodes': 'fullyAllocatedNodes',
        'total_cards': 'totalCards',
        'used_cards': 'usedCards',
        'fragment_cards': 'fragmentCards',
        'idle_node_cards': 'idleNodeCards',
        'node_pool': 'nodePool'
    }

    def __init__(self, total_nodes=None, partially_allocated_nodes=None, idle_nodes=None, fully_allocated_nodes=None, total_cards=None, used_cards=None, fragment_cards=None, idle_node_cards=None, node_pool=None):
        r"""NodeFragmentation

        The model defined in huaweicloud sdk

        :param total_nodes: 参与统计的节点总数（含NPU/GPU卡的节点）。
        :type total_nodes: int
        :param partially_allocated_nodes: 部分NPU/GPU被占用节点数。
        :type partially_allocated_nodes: int
        :param idle_nodes: 完整资源节点数（全部卡未用）。
        :type idle_nodes: int
        :param fully_allocated_nodes: 卡被全部使用的节点。
        :type fully_allocated_nodes: int
        :param total_cards: 总NPU/GPU卡数。
        :type total_cards: str
        :param used_cards: 已用NPU/GPU卡数。
        :type used_cards: str
        :param fragment_cards: 碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。
        :type fragment_cards: str
        :param idle_node_cards: 完全空闲节点上的全部物理卡。
        :type idle_node_cards: str
        :param node_pool: 节点池名称。
        :type node_pool: str
        """
        
        

        self._total_nodes = None
        self._partially_allocated_nodes = None
        self._idle_nodes = None
        self._fully_allocated_nodes = None
        self._total_cards = None
        self._used_cards = None
        self._fragment_cards = None
        self._idle_node_cards = None
        self._node_pool = None
        self.discriminator = None

        if total_nodes is not None:
            self.total_nodes = total_nodes
        if partially_allocated_nodes is not None:
            self.partially_allocated_nodes = partially_allocated_nodes
        if idle_nodes is not None:
            self.idle_nodes = idle_nodes
        if fully_allocated_nodes is not None:
            self.fully_allocated_nodes = fully_allocated_nodes
        if total_cards is not None:
            self.total_cards = total_cards
        if used_cards is not None:
            self.used_cards = used_cards
        if fragment_cards is not None:
            self.fragment_cards = fragment_cards
        if idle_node_cards is not None:
            self.idle_node_cards = idle_node_cards
        if node_pool is not None:
            self.node_pool = node_pool

    @property
    def total_nodes(self):
        r"""Gets the total_nodes of this NodeFragmentation.

        参与统计的节点总数（含NPU/GPU卡的节点）。

        :return: The total_nodes of this NodeFragmentation.
        :rtype: int
        """
        return self._total_nodes

    @total_nodes.setter
    def total_nodes(self, total_nodes):
        r"""Sets the total_nodes of this NodeFragmentation.

        参与统计的节点总数（含NPU/GPU卡的节点）。

        :param total_nodes: The total_nodes of this NodeFragmentation.
        :type total_nodes: int
        """
        self._total_nodes = total_nodes

    @property
    def partially_allocated_nodes(self):
        r"""Gets the partially_allocated_nodes of this NodeFragmentation.

        部分NPU/GPU被占用节点数。

        :return: The partially_allocated_nodes of this NodeFragmentation.
        :rtype: int
        """
        return self._partially_allocated_nodes

    @partially_allocated_nodes.setter
    def partially_allocated_nodes(self, partially_allocated_nodes):
        r"""Sets the partially_allocated_nodes of this NodeFragmentation.

        部分NPU/GPU被占用节点数。

        :param partially_allocated_nodes: The partially_allocated_nodes of this NodeFragmentation.
        :type partially_allocated_nodes: int
        """
        self._partially_allocated_nodes = partially_allocated_nodes

    @property
    def idle_nodes(self):
        r"""Gets the idle_nodes of this NodeFragmentation.

        完整资源节点数（全部卡未用）。

        :return: The idle_nodes of this NodeFragmentation.
        :rtype: int
        """
        return self._idle_nodes

    @idle_nodes.setter
    def idle_nodes(self, idle_nodes):
        r"""Sets the idle_nodes of this NodeFragmentation.

        完整资源节点数（全部卡未用）。

        :param idle_nodes: The idle_nodes of this NodeFragmentation.
        :type idle_nodes: int
        """
        self._idle_nodes = idle_nodes

    @property
    def fully_allocated_nodes(self):
        r"""Gets the fully_allocated_nodes of this NodeFragmentation.

        卡被全部使用的节点。

        :return: The fully_allocated_nodes of this NodeFragmentation.
        :rtype: int
        """
        return self._fully_allocated_nodes

    @fully_allocated_nodes.setter
    def fully_allocated_nodes(self, fully_allocated_nodes):
        r"""Sets the fully_allocated_nodes of this NodeFragmentation.

        卡被全部使用的节点。

        :param fully_allocated_nodes: The fully_allocated_nodes of this NodeFragmentation.
        :type fully_allocated_nodes: int
        """
        self._fully_allocated_nodes = fully_allocated_nodes

    @property
    def total_cards(self):
        r"""Gets the total_cards of this NodeFragmentation.

        总NPU/GPU卡数。

        :return: The total_cards of this NodeFragmentation.
        :rtype: str
        """
        return self._total_cards

    @total_cards.setter
    def total_cards(self, total_cards):
        r"""Sets the total_cards of this NodeFragmentation.

        总NPU/GPU卡数。

        :param total_cards: The total_cards of this NodeFragmentation.
        :type total_cards: str
        """
        self._total_cards = total_cards

    @property
    def used_cards(self):
        r"""Gets the used_cards of this NodeFragmentation.

        已用NPU/GPU卡数。

        :return: The used_cards of this NodeFragmentation.
        :rtype: str
        """
        return self._used_cards

    @used_cards.setter
    def used_cards(self, used_cards):
        r"""Sets the used_cards of this NodeFragmentation.

        已用NPU/GPU卡数。

        :param used_cards: The used_cards of this NodeFragmentation.
        :type used_cards: str
        """
        self._used_cards = used_cards

    @property
    def fragment_cards(self):
        r"""Gets the fragment_cards of this NodeFragmentation.

        碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。

        :return: The fragment_cards of this NodeFragmentation.
        :rtype: str
        """
        return self._fragment_cards

    @fragment_cards.setter
    def fragment_cards(self, fragment_cards):
        r"""Sets the fragment_cards of this NodeFragmentation.

        碎片NPU/GPU卡数，节点上使用部分NPU/GPU卡，剩余未使用的卡计入碎片卡数，节点未被使用NPU/GPU的情况不计入碎片卡数。

        :param fragment_cards: The fragment_cards of this NodeFragmentation.
        :type fragment_cards: str
        """
        self._fragment_cards = fragment_cards

    @property
    def idle_node_cards(self):
        r"""Gets the idle_node_cards of this NodeFragmentation.

        完全空闲节点上的全部物理卡。

        :return: The idle_node_cards of this NodeFragmentation.
        :rtype: str
        """
        return self._idle_node_cards

    @idle_node_cards.setter
    def idle_node_cards(self, idle_node_cards):
        r"""Sets the idle_node_cards of this NodeFragmentation.

        完全空闲节点上的全部物理卡。

        :param idle_node_cards: The idle_node_cards of this NodeFragmentation.
        :type idle_node_cards: str
        """
        self._idle_node_cards = idle_node_cards

    @property
    def node_pool(self):
        r"""Gets the node_pool of this NodeFragmentation.

        节点池名称。

        :return: The node_pool of this NodeFragmentation.
        :rtype: str
        """
        return self._node_pool

    @node_pool.setter
    def node_pool(self, node_pool):
        r"""Sets the node_pool of this NodeFragmentation.

        节点池名称。

        :param node_pool: The node_pool of this NodeFragmentation.
        :type node_pool: str
        """
        self._node_pool = node_pool

    def to_dict(self):
        result = {}

        for attr, _ in self.openapi_types.items():
            value = getattr(self, attr)
            if isinstance(value, list):
                result[attr] = list(map(
                    lambda x: x.to_dict() if hasattr(x, "to_dict") else x,
                    value
                ))
            elif hasattr(value, "to_dict"):
                result[attr] = value.to_dict()
            elif isinstance(value, dict):
                result[attr] = dict(map(
                    lambda item: (item[0], item[1].to_dict())
                    if hasattr(item[1], "to_dict") else item,
                    value.items()
                ))
            else:
                if attr in self.sensitive_list:
                    result[attr] = "****"
                else:
                    result[attr] = value

        return result

    def to_str(self):
        """Returns the string representation of the model"""
        import simplejson as json
        return json.dumps(sanitize_for_serialization(self), ensure_ascii=False)

    def __repr__(self):
        """For `print`"""
        return self.to_str()

    def __eq__(self, other):
        """Returns true if both objects are equal"""
        if not isinstance(other, NodeFragmentation):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
