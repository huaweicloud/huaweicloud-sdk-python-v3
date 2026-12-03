# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class ImageConfigRootfs:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'type': 'str',
        'diff_ids': 'list[str]'
    }

    attribute_map = {
        'type': 'type',
        'diff_ids': 'diff_ids'
    }

    def __init__(self, type=None, diff_ids=None):
        r"""ImageConfigRootfs

        The model defined in huaweicloud sdk

        :param type: 根文件系统的类型，当前取值为layers
        :type type: str
        :param diff_ids: 镜像层的摘要列表
        :type diff_ids: list[str]
        """
        
        

        self._type = None
        self._diff_ids = None
        self.discriminator = None

        if type is not None:
            self.type = type
        if diff_ids is not None:
            self.diff_ids = diff_ids

    @property
    def type(self):
        r"""Gets the type of this ImageConfigRootfs.

        根文件系统的类型，当前取值为layers

        :return: The type of this ImageConfigRootfs.
        :rtype: str
        """
        return self._type

    @type.setter
    def type(self, type):
        r"""Sets the type of this ImageConfigRootfs.

        根文件系统的类型，当前取值为layers

        :param type: The type of this ImageConfigRootfs.
        :type type: str
        """
        self._type = type

    @property
    def diff_ids(self):
        r"""Gets the diff_ids of this ImageConfigRootfs.

        镜像层的摘要列表

        :return: The diff_ids of this ImageConfigRootfs.
        :rtype: list[str]
        """
        return self._diff_ids

    @diff_ids.setter
    def diff_ids(self, diff_ids):
        r"""Sets the diff_ids of this ImageConfigRootfs.

        镜像层的摘要列表

        :param diff_ids: The diff_ids of this ImageConfigRootfs.
        :type diff_ids: list[str]
        """
        self._diff_ids = diff_ids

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
        if not isinstance(other, ImageConfigRootfs):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
