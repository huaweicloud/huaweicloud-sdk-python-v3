# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CountServerByHdaVersionReq:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'agent_version_filters': 'list[HdaVersionFilter]'
    }

    attribute_map = {
        'agent_version_filters': 'agent_version_filters'
    }

    def __init__(self, agent_version_filters=None):
        r"""CountServerByHdaVersionReq

        The model defined in huaweicloud sdk

        :param agent_version_filters: HDA版本过滤条件列表。
        :type agent_version_filters: list[:class:`huaweicloudsdkworkspaceapp.v1.HdaVersionFilter`]
        """
        
        

        self._agent_version_filters = None
        self.discriminator = None

        self.agent_version_filters = agent_version_filters

    @property
    def agent_version_filters(self):
        r"""Gets the agent_version_filters of this CountServerByHdaVersionReq.

        HDA版本过滤条件列表。

        :return: The agent_version_filters of this CountServerByHdaVersionReq.
        :rtype: list[:class:`huaweicloudsdkworkspaceapp.v1.HdaVersionFilter`]
        """
        return self._agent_version_filters

    @agent_version_filters.setter
    def agent_version_filters(self, agent_version_filters):
        r"""Sets the agent_version_filters of this CountServerByHdaVersionReq.

        HDA版本过滤条件列表。

        :param agent_version_filters: The agent_version_filters of this CountServerByHdaVersionReq.
        :type agent_version_filters: list[:class:`huaweicloudsdkworkspaceapp.v1.HdaVersionFilter`]
        """
        self._agent_version_filters = agent_version_filters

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
        if not isinstance(other, CountServerByHdaVersionReq):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
