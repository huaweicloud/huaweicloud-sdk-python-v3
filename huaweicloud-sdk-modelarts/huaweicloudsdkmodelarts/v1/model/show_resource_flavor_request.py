# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ShowResourceFlavorRequest:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resourceflavor_name': 'str',
        'pool': 'str',
        'node_pool': 'str'
    }

    attribute_map = {
        'resourceflavor_name': 'resourceflavor_name',
        'pool': 'pool',
        'node_pool': 'nodePool'
    }

    def __init__(self, resourceflavor_name=None, pool=None, node_pool=None):
        r"""ShowResourceFlavorRequest

        The model defined in huaweicloud sdk

        :param resourceflavor_name: **参数解释**：资源规格名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。
        :type resourceflavor_name: str
        :param pool: **参数解释**：使用该资源规格的资源池。 **约束限制**：可选。与nodePool参数配合使用，适用于A3资源规格。 **取值范围**：资源池id。 **默认取值**：不涉及。
        :type pool: str
        :param node_pool: **参数解释**：使用该资源规格的节点池。 **约束限制**：可选。与pool参数配合使用，适用于A3资源规格。 **取值范围**：节点池名称。 **默认取值**：不涉及。
        :type node_pool: str
        """
        
        

        self._resourceflavor_name = None
        self._pool = None
        self._node_pool = None
        self.discriminator = None

        self.resourceflavor_name = resourceflavor_name
        if pool is not None:
            self.pool = pool
        if node_pool is not None:
            self.node_pool = node_pool

    @property
    def resourceflavor_name(self):
        r"""Gets the resourceflavor_name of this ShowResourceFlavorRequest.

        **参数解释**：资源规格名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :return: The resourceflavor_name of this ShowResourceFlavorRequest.
        :rtype: str
        """
        return self._resourceflavor_name

    @resourceflavor_name.setter
    def resourceflavor_name(self, resourceflavor_name):
        r"""Sets the resourceflavor_name of this ShowResourceFlavorRequest.

        **参数解释**：资源规格名称。 **约束限制**：不涉及。 **取值范围**：不涉及。 **默认取值**：不涉及。

        :param resourceflavor_name: The resourceflavor_name of this ShowResourceFlavorRequest.
        :type resourceflavor_name: str
        """
        self._resourceflavor_name = resourceflavor_name

    @property
    def pool(self):
        r"""Gets the pool of this ShowResourceFlavorRequest.

        **参数解释**：使用该资源规格的资源池。 **约束限制**：可选。与nodePool参数配合使用，适用于A3资源规格。 **取值范围**：资源池id。 **默认取值**：不涉及。

        :return: The pool of this ShowResourceFlavorRequest.
        :rtype: str
        """
        return self._pool

    @pool.setter
    def pool(self, pool):
        r"""Sets the pool of this ShowResourceFlavorRequest.

        **参数解释**：使用该资源规格的资源池。 **约束限制**：可选。与nodePool参数配合使用，适用于A3资源规格。 **取值范围**：资源池id。 **默认取值**：不涉及。

        :param pool: The pool of this ShowResourceFlavorRequest.
        :type pool: str
        """
        self._pool = pool

    @property
    def node_pool(self):
        r"""Gets the node_pool of this ShowResourceFlavorRequest.

        **参数解释**：使用该资源规格的节点池。 **约束限制**：可选。与pool参数配合使用，适用于A3资源规格。 **取值范围**：节点池名称。 **默认取值**：不涉及。

        :return: The node_pool of this ShowResourceFlavorRequest.
        :rtype: str
        """
        return self._node_pool

    @node_pool.setter
    def node_pool(self, node_pool):
        r"""Sets the node_pool of this ShowResourceFlavorRequest.

        **参数解释**：使用该资源规格的节点池。 **约束限制**：可选。与pool参数配合使用，适用于A3资源规格。 **取值范围**：节点池名称。 **默认取值**：不涉及。

        :param node_pool: The node_pool of this ShowResourceFlavorRequest.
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
        if not isinstance(other, ShowResourceFlavorRequest):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
