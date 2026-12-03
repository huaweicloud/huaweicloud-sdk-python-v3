# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchOperateNodesRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'hypernode_ids': 'list[str]',
        'node_ids': 'list[str]'
    }

    attribute_map = {
        'hypernode_ids': 'hypernode_ids',
        'node_ids': 'node_ids'
    }

    def __init__(self, hypernode_ids=None, node_ids=None):
        r"""BatchOperateNodesRequestBody

        The model defined in huaweicloud sdk

        :param hypernode_ids: **参数解释** : 超节点ID列表。 **约束限制** : 单次最多3个，与node_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type hypernode_ids: list[str]
        :param node_ids: **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 
        :type node_ids: list[str]
        """
        
        

        self._hypernode_ids = None
        self._node_ids = None
        self.discriminator = None

        if hypernode_ids is not None:
            self.hypernode_ids = hypernode_ids
        if node_ids is not None:
            self.node_ids = node_ids

    @property
    def hypernode_ids(self):
        r"""Gets the hypernode_ids of this BatchOperateNodesRequestBody.

        **参数解释** : 超节点ID列表。 **约束限制** : 单次最多3个，与node_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The hypernode_ids of this BatchOperateNodesRequestBody.
        :rtype: list[str]
        """
        return self._hypernode_ids

    @hypernode_ids.setter
    def hypernode_ids(self, hypernode_ids):
        r"""Sets the hypernode_ids of this BatchOperateNodesRequestBody.

        **参数解释** : 超节点ID列表。 **约束限制** : 单次最多3个，与node_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param hypernode_ids: The hypernode_ids of this BatchOperateNodesRequestBody.
        :type hypernode_ids: list[str]
        """
        self._hypernode_ids = hypernode_ids

    @property
    def node_ids(self):
        r"""Gets the node_ids of this BatchOperateNodesRequestBody.

        **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :return: The node_ids of this BatchOperateNodesRequestBody.
        :rtype: list[str]
        """
        return self._node_ids

    @node_ids.setter
    def node_ids(self, node_ids):
        r"""Sets the node_ids of this BatchOperateNodesRequestBody.

        **参数解释** : 节点ID列表。 **约束限制** : 单次最多128个，与hypernode_ids互斥。 **取值范围** : 不涉及。 **默认取值** : 不涉及。 

        :param node_ids: The node_ids of this BatchOperateNodesRequestBody.
        :type node_ids: list[str]
        """
        self._node_ids = node_ids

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
        if not isinstance(other, BatchOperateNodesRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
