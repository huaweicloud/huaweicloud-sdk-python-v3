# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class NodePoolStatus:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'resources': 'NodePoolStatusResources',
        'node_fragmentation': 'NodeFragmentation'
    }

    attribute_map = {
        'resources': 'resources',
        'node_fragmentation': 'nodeFragmentation'
    }

    def __init__(self, resources=None, node_fragmentation=None):
        r"""NodePoolStatus

        The model defined in huaweicloud sdk

        :param resources: 
        :type resources: :class:`huaweicloudsdkmodelarts.v1.NodePoolStatusResources`
        :param node_fragmentation: 
        :type node_fragmentation: :class:`huaweicloudsdkmodelarts.v1.NodeFragmentation`
        """
        
        

        self._resources = None
        self._node_fragmentation = None
        self.discriminator = None

        if resources is not None:
            self.resources = resources
        if node_fragmentation is not None:
            self.node_fragmentation = node_fragmentation

    @property
    def resources(self):
        r"""Gets the resources of this NodePoolStatus.

        :return: The resources of this NodePoolStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodePoolStatusResources`
        """
        return self._resources

    @resources.setter
    def resources(self, resources):
        r"""Sets the resources of this NodePoolStatus.

        :param resources: The resources of this NodePoolStatus.
        :type resources: :class:`huaweicloudsdkmodelarts.v1.NodePoolStatusResources`
        """
        self._resources = resources

    @property
    def node_fragmentation(self):
        r"""Gets the node_fragmentation of this NodePoolStatus.

        :return: The node_fragmentation of this NodePoolStatus.
        :rtype: :class:`huaweicloudsdkmodelarts.v1.NodeFragmentation`
        """
        return self._node_fragmentation

    @node_fragmentation.setter
    def node_fragmentation(self, node_fragmentation):
        r"""Sets the node_fragmentation of this NodePoolStatus.

        :param node_fragmentation: The node_fragmentation of this NodePoolStatus.
        :type node_fragmentation: :class:`huaweicloudsdkmodelarts.v1.NodeFragmentation`
        """
        self._node_fragmentation = node_fragmentation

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
        if not isinstance(other, NodePoolStatus):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
