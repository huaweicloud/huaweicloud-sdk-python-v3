# coding: utf-8

from huaweicloudsdkcore.utils.http_utils import sanitize_for_serialization


class Software:

    """
    Attributes:
      openapi_types (dict): The key is attribute name
                            and the value is attribute type.
      attribute_map (dict): The key is attribute name
                            and the value is json key in definition.
    """
    sensitive_list = []

    openapi_types = {
        'version': 'str',
        'family': 'str',
        'software_type': 'str',
        'description': 'str',
        'status': 'str',
        'files': 'list[SoftwareFile]'
    }

    attribute_map = {
        'version': 'version',
        'family': 'family',
        'software_type': 'software_type',
        'description': 'description',
        'status': 'status',
        'files': 'files'
    }

    def __init__(self, version=None, family=None, software_type=None, description=None, status=None, files=None):
        r"""Software

        The model defined in huaweicloud sdk

        :param version: **参数解释**: 软件版本号。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 
        :type version: str
        :param family: **参数解释**: 按芯片类型过滤软件。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\&quot;_\&quot;、\&quot;-\&quot;、\&quot;.\&quot;组成。 **默认取值**: 不涉及。 
        :type family: str
        :param software_type: **参数解释**: 按软件类型规格筛选软件。 **约束限制**: 不涉及。 **取值范围**:  - ASCEND_HDK：昇腾HDK。  **默认取值**: 不涉及。 
        :type software_type: str
        :param description: **参数解释**: 软件版本描述信息。 **取值范围**: 长度1-256。 
        :type description: str
        :param status: **参数解释**: 软件状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：可用。 - INACTIVE：不可用。 
        :type status: str
        :param files: **参数解释**: 软件包列表。 **取值范围**: 软件包数量最多10个。 
        :type files: list[:class:`huaweicloudsdkaics.v2.SoftwareFile`]
        """
        
        

        self._version = None
        self._family = None
        self._software_type = None
        self._description = None
        self._status = None
        self._files = None
        self.discriminator = None

        self.version = version
        self.family = family
        self.software_type = software_type
        if description is not None:
            self.description = description
        self.status = status
        if files is not None:
            self.files = files

    @property
    def version(self):
        r"""Gets the version of this Software.

        **参数解释**: 软件版本号。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :return: The version of this Software.
        :rtype: str
        """
        return self._version

    @version.setter
    def version(self, version):
        r"""Sets the version of this Software.

        **参数解释**: 软件版本号。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 

        :param version: The version of this Software.
        :type version: str
        """
        self._version = version

    @property
    def family(self):
        r"""Gets the family of this Software.

        **参数解释**: 按芯片类型过滤软件。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :return: The family of this Software.
        :rtype: str
        """
        return self._family

    @family.setter
    def family(self, family):
        r"""Sets the family of this Software.

        **参数解释**: 按芯片类型过滤软件。 **约束限制**: 不涉及。 **取值范围**: 长度1-64，只能由英文字母、数字及\"_\"、\"-\"、\".\"组成。 **默认取值**: 不涉及。 

        :param family: The family of this Software.
        :type family: str
        """
        self._family = family

    @property
    def software_type(self):
        r"""Gets the software_type of this Software.

        **参数解释**: 按软件类型规格筛选软件。 **约束限制**: 不涉及。 **取值范围**:  - ASCEND_HDK：昇腾HDK。  **默认取值**: 不涉及。 

        :return: The software_type of this Software.
        :rtype: str
        """
        return self._software_type

    @software_type.setter
    def software_type(self, software_type):
        r"""Sets the software_type of this Software.

        **参数解释**: 按软件类型规格筛选软件。 **约束限制**: 不涉及。 **取值范围**:  - ASCEND_HDK：昇腾HDK。  **默认取值**: 不涉及。 

        :param software_type: The software_type of this Software.
        :type software_type: str
        """
        self._software_type = software_type

    @property
    def description(self):
        r"""Gets the description of this Software.

        **参数解释**: 软件版本描述信息。 **取值范围**: 长度1-256。 

        :return: The description of this Software.
        :rtype: str
        """
        return self._description

    @description.setter
    def description(self, description):
        r"""Sets the description of this Software.

        **参数解释**: 软件版本描述信息。 **取值范围**: 长度1-256。 

        :param description: The description of this Software.
        :type description: str
        """
        self._description = description

    @property
    def status(self):
        r"""Gets the status of this Software.

        **参数解释**: 软件状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：可用。 - INACTIVE：不可用。 

        :return: The status of this Software.
        :rtype: str
        """
        return self._status

    @status.setter
    def status(self, status):
        r"""Sets the status of this Software.

        **参数解释**: 软件状态。 **约束限制**: 不涉及。 **取值范围**:  - ACTIVE：可用。 - INACTIVE：不可用。 

        :param status: The status of this Software.
        :type status: str
        """
        self._status = status

    @property
    def files(self):
        r"""Gets the files of this Software.

        **参数解释**: 软件包列表。 **取值范围**: 软件包数量最多10个。 

        :return: The files of this Software.
        :rtype: list[:class:`huaweicloudsdkaics.v2.SoftwareFile`]
        """
        return self._files

    @files.setter
    def files(self, files):
        r"""Sets the files of this Software.

        **参数解释**: 软件包列表。 **取值范围**: 软件包数量最多10个。 

        :param files: The files of this Software.
        :type files: list[:class:`huaweicloudsdkaics.v2.SoftwareFile`]
        """
        self._files = files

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
        if not isinstance(other, Software):
            return False

        return self.__dict__ == other.__dict__

    def __ne__(self, other):
        """Returns true if both objects are not equal"""
        return not self == other
