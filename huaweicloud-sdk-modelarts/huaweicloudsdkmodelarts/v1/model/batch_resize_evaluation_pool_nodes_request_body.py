# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class BatchResizeEvaluationPoolNodesRequestBody:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'nodes': 'list[ResizeEvaluationNodeInfo]',
        'source': 'NodeResizeEvaluationParams'
    }

    attribute_map = {
        'nodes': 'nodes',
        'source': 'source'
    }

    def __init__(self, nodes=None, source=None):
        r"""BatchResizeEvaluationPoolNodesRequestBody

        The model defined in huaweicloud sdk

        :param nodes: **参数解释**：待扩缩容评估的超节点信息。 **约束限制**：不涉及。
        :type nodes: list[:class:`huaweicloudsdkmodelarts.v1.ResizeEvaluationNodeInfo`]
        :param source: 
        :type source: :class:`huaweicloudsdkmodelarts.v1.NodeResizeEvaluationParams`
        """
        
        

        self._nodes = None
        self._source = None
        self.discriminator = None

        self.nodes = nodes
        self.source = source

    @property
    def nodes(self):
        r"""Gets the nodes of this BatchResizeEvaluationPoolNodesRequestBody.

        **参数解释**：待扩缩容评估的超节点信息。 **约束限制**：不涉及。

        :return: The nodes of this BatchResizeEvaluationPoolNodesRequestBody.
        :rtype: list[:class:`huaweicloudsdkmodelarts.v1.ResizeEvaluationNodeInfo`]
        """
        return self._nodes

    @nodes.setter
    def nodes(self, nodes):
        r"""Sets the nodes of this BatchResizeEvaluationPoolNodesRequestBody.

        **参数解释**：待扩缩容评估的超节点信息。 **约束限制**：不涉及。

        :param nodes: The nodes of this BatchResizeEvaluationPoolNodesRequestBody.
        :type nodes: list[:class:`huaweicloudsdkmodelarts.v1.ResizeEvaluationNodeInfo`]
        """
        self._nodes = nodes

    @property
    def source(self):
        r"""Gets the source of this BatchResizeEvaluationPoolNodesRequestBody.

        :return: The source of this BatchResizeEvaluationPoolNodesRequestBody.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeResizeEvaluationParams`
        """
        return self._source

    @source.setter
    def source(self, source):
        r"""Sets the source of this BatchResizeEvaluationPoolNodesRequestBody.

        :param source: The source of this BatchResizeEvaluationPoolNodesRequestBody.
        :type source: :class:`huaweicloudsdkmodelarts.v1.NodeResizeEvaluationParams`
        """
        self._source = source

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
        if not isinstance(other, BatchResizeEvaluationPoolNodesRequestBody):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
