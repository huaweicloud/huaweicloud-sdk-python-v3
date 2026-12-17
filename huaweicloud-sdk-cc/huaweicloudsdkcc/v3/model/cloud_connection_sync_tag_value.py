# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class CloudConnectionSyncTagValue:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'sync_tag': 'list[str]'
    }

    attribute_map = {
        'sync_tag': 'sync_tag'
    }

    def __init__(self, sync_tag=None):
        r"""CloudConnectionSyncTagValue

        The model defined in huaweicloud sdk

        :param sync_tag: - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。
        :type sync_tag: list[str]
        """
        
        

        self._sync_tag = None
        self.discriminator = None

        if sync_tag is not None:
            self.sync_tag = sync_tag

    @property
    def sync_tag(self):
        r"""Gets the sync_tag of this CloudConnectionSyncTagValue.

        - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。

        :return: The sync_tag of this CloudConnectionSyncTagValue.
        :rtype: list[str]
        """
        return self._sync_tag

    @sync_tag.setter
    def sync_tag(self, sync_tag):
        r"""Sets the sync_tag of this CloudConnectionSyncTagValue.

        - 参数解释：云连接实例的同步标签，用于标识需要同步的资源类型。 - 约束限制：不涉及。 - 取值范围：   - gcb: 同步全域互联带宽 - 默认取值：无。

        :param sync_tag: The sync_tag of this CloudConnectionSyncTagValue.
        :type sync_tag: list[str]
        """
        self._sync_tag = sync_tag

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
        if not isinstance(other, CloudConnectionSyncTagValue):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
